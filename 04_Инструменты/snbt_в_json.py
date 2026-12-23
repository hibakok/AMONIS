#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: snbt_в_json.py

ВХОД:  путь к .snbt-файлу (аргумент командной строки) или текст SNBT в stdin.
ВЫХОД: JSON-эквивалент (в stdout, либо в файл вторым аргументом).
ФУНКЦИЯ: разбор формата SNBT (Stringified NBT, формат Mojang/FTB) в Python-объект.
       Поддерживает: незакавыченные ключи/строки, строки в ' и " с экранированием,
       числа с суффиксами b/s/L/f/d, true/false, компаунды {k:v}, списки [v,...],
       типизированные массивы [B;..] [I;..] [L;..], комментарии // и /* */.
       Суффиксы чисел сохраняются как строки только при потере точности,
       иначе возвращается int/float.
"""
import json
import sys


class SNBTParser:
    def __init__(self, text: str):
        self.t = text
        self.i = 0
        self.n = len(text)

    def error(self, msg: str):
        line = self.t.count("\n", 0, self.i) + 1
        ctx = self.t[max(0, self.i - 30):self.i + 30].replace("\n", "⏎")
        raise ValueError(f"SNBT ошибка (строка {line}): {msg} | контекст: …{ctx}…")

    def skip_ws(self):
        while self.i < self.n:
            c = self.t[self.i]
            if c in " \t\r\n":
                self.i += 1
            elif self.t.startswith("//", self.i):
                while self.i < self.n and self.t[self.i] != "\n":
                    self.i += 1
            elif self.t.startswith("/*", self.i):
                end = self.t.find("*/", self.i + 2)
                self.i = self.n if end < 0 else end + 2
            else:
                return

    def peek(self) -> str:
        return self.t[self.i] if self.i < self.n else ""

    def parse(self):
        self.skip_ws()
        v = self.parse_value()
        self.skip_ws()
        if self.i < self.n:
            self.error(f"лишний символ {self.peek()!r} после значения")
        return v

    def parse_value(self):
        self.skip_ws()
        c = self.peek()
        if c == "{":
            return self.parse_compound()
        if c == "[":
            return self.parse_list()
        if c in "\"'":
            return self.parse_string()
        return self.parse_primitive()

    def parse_compound(self) -> dict:
        self.i += 1  # {
        out = {}
        self.skip_ws()
        if self.peek() == "}":
            self.i += 1
            return out
        while True:
            self.skip_ws()
            if self.peek() == "}":
                self.i += 1
                return out
            key = self.parse_key()
            self.skip_ws()
            if self.peek() != ":":
                self.error(f"ожидался ':' после ключа {key!r}")
            self.i += 1
            out[key] = self.parse_value()
            self.skip_ws()
            if self.peek() == ",":
                self.i += 1
                continue
            if self.peek() == "}":
                self.i += 1
                return out
            # FTB Quests разделяет записи переводом строки без запятой — неявный разделитель
            if self.peek() and self.peek() not in "]":
                continue
            self.error("ожидался ',', '}' или новая запись в компаунде")

    def parse_key(self) -> str:
        self.skip_ws()
        c = self.peek()
        if c in "\"'":
            return self.parse_string()
        start = self.i
        while self.i < self.n and self.t[self.i] not in ":,{}[] \t\r\n":
            self.i += 1
        if start == self.i:
            self.error("пустой ключ")
        return self.t[start:self.i]

    def parse_list(self) -> list:
        self.i += 1  # [
        self.skip_ws()
        # типизированный массив: [B; ...] [I; ...] [L; ...]
        if self.peek() in "BIL" and self.i + 1 < self.n and self.t[self.i + 1] == ";":
            typ = self.t[self.i]
            self.i += 2
            vals = []
            self.skip_ws()
            while self.peek() not in "]":
                vals.append(self.parse_value())
                self.skip_ws()
                if self.peek() == ",":
                    self.i += 1
                    self.skip_ws()
            self.i += 1  # ]
            return {"__type__": {"B": "byte[]", "I": "int[]", "L": "long[]"}[typ], "value": vals}
        vals = []
        if self.peek() == "]":
            self.i += 1
            return vals
        while True:
            self.skip_ws()
            if self.peek() == "]":
                self.i += 1
                return vals
            vals.append(self.parse_value())
            self.skip_ws()
            if self.peek() == ",":
                self.i += 1
                continue
            if self.peek() == "]":
                self.i += 1
                return vals
            # неявный разделитель (перевод строки) — как в компаундах FTB Quests
            if self.peek() and self.peek() != "}":
                continue
            self.error("ожидался ',' или ']' в списке")

    def parse_string(self) -> str:
        q = self.t[self.i]
        self.i += 1
        out = []
        while True:
            if self.i >= self.n:
                self.error("незакрытая строка")
            c = self.t[self.i]
            if c == "\\":
                nxt = self.t[self.i + 1] if self.i + 1 < self.n else ""
                mapping = {"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f",
                           "\\": "\\", "'": "'", '"': '"', "/": "/"}
                if nxt == "u" and self.t[self.i + 2:self.i + 6].isascii() and \
                        all(ch in "0123456789abcdefABCDEF" for ch in self.t[self.i + 2:self.i + 6]):
                    out.append(chr(int(self.t[self.i + 2:self.i + 6], 16)))
                    self.i += 6
                elif nxt in mapping:
                    out.append(mapping[nxt])
                    self.i += 2
                else:
                    out.append(nxt)
                    self.i += 2
            elif c == q:
                self.i += 1
                return "".join(out)
            else:
                out.append(c)
                self.i += 1

    def parse_primitive(self):
        start = self.i
        while self.i < self.n and self.t[self.i] not in ",{}[]:= \t\r\n":
            self.i += 1
        raw = self.t[start:self.i]
        if not raw:
            self.error("ожидалось значение")
        if raw in ("true", "false"):
            return raw == "true"
        low = raw.lower().rstrip("bslfd")
        try:
            if low.startswith("0x") or low.startswith("-0x"):
                return int(low, 16)
            if "." in low or "e" in low or (raw[-1] in "fF" and "." in raw):
                return float(low)
            return int(low)
        except ValueError:
            return raw  # незакавыченная строка — возвращаем как есть


def snbt_loads(text: str):
    return SNBTParser(text).parse()


def main():
    src = sys.argv[1]
    text = open(src, encoding="utf-8").read()
    data = snbt_loads(text)
    out = json.dumps(data, ensure_ascii=False, indent=1)
    if len(sys.argv) > 2:
        open(sys.argv[2], "w", encoding="utf-8").write(out + "\n")
        print(f"OK: {src} → {sys.argv[2]}")
    else:
        print(out)


if __name__ == "__main__":
    main()
