#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: байткод_мода.py

ВХОД:  путь к JAR-файлу мода (аргумент 1).
ВЫХОД: печать в stdout — по каждому .class: список классов/полей/методов
       (константный пул, включая строки), которые упоминает код.
       С ключом --strings печатает ТОЛЬКО строки константного пула.
ФУНКЦИЯ: собственный минимальный анализатор Java-байткода (без сторонних
       библиотек): парсит константный пул каждого .class в JAR и извлекает:
       - ссылки на классы (CONSTANT_Class) — что использует мод;
       - строки (CONSTANT_String) — тексты, id предметов, команды;
       - поля (CONSTANT_Fieldref) и методы (CONSTANT_Methodref) — API,
         который вызывает/реализует мод;
       - дескрипторы методов — сигнатуры.
       Используется для шага «байткод» конвейера разбора мода, когда в JAR
       нет данных (маленькие моды — чистый код).
"""
import struct
import sys
import zipfile

# Теги константного пула Java (спецификация JVM, глава 4)
TAG_UTF8 = 1
TAG_INT = 3
TAG_FLOAT = 4
TAG_LONG = 5
TAG_DOUBLE = 6
TAG_CLASS = 7
TAG_STRING = 8
TAG_FIELDREF = 9
TAG_METHODREF = 10
TAG_IFACEMETHODREF = 11
TAG_NAMEANDTYPE = 12
TAG_METHODHANDLE = 15
TAG_METHODTYPE = 16
TAG_DYNAMIC = 17
TAG_INVOKEDYNAMIC = 18
TAG_MODULE = 19
TAG_PACKAGE = 20

# Длины записей константного пула ПОСЛЕ тега (спецификация JVM):
#   utf8: 2 + len; int/float: 4; long/double: 8 (2 слота); class/string/
#   methodtype/module/package: 2 (индекс); fieldref/methodref/ifaceref/
#   nameandtype/dynamic/invokedynamic: 4 (два индекса); methodhandle: 3.
LEN_3 = {TAG_CLASS, TAG_STRING, TAG_METHODTYPE, TAG_MODULE, TAG_PACKAGE}
LEN_5 = {TAG_INT, TAG_FLOAT}
LEN_5_2IDX = {TAG_FIELDREF, TAG_METHODREF, TAG_IFACEMETHODREF, TAG_NAMEANDTYPE,
              TAG_DYNAMIC, TAG_INVOKEDYNAMIC}
LEN_8_2SLOTS = {TAG_LONG, TAG_DOUBLE}  # после тега 8 байт, занимает 2 слота пула


def parse_constant_pool(data: bytes) -> dict:
    """Байты .class (от магии) → {'utf8': [...], 'classes': [...],
    'strings': [...], 'fieldrefs': [...], 'methodrefs': [...],
    'ifacerefs': [...], 'nameandtype': [...]}.
    Выбрасывает ValueError при повреждённом классе."""
    if data[:4] != b"\xca\xfe\xba\xbe":
        raise ValueError("не Java-класс (нет магии)")
    count = struct.unpack(">H", data[8:10])[0]
    pos = 10
    cp = [None] * count  # индексы 1..count-1
    idx = 1
    while idx < count:
        tag = data[pos]
        pos += 1
        if tag == TAG_UTF8:
            ln = struct.unpack(">H", data[pos:pos + 2])[0]
            pos += 2
            cp[idx] = (TAG_UTF8, data[pos:pos + ln].decode("utf-8", errors="replace"))
            pos += ln
        elif tag in LEN_3:
            cp[idx] = (tag, struct.unpack(">H", data[pos:pos + 2]))
            pos += 2
        elif tag in LEN_5:
            cp[idx] = (tag, None)
            pos += 4
        elif tag in LEN_5_2IDX:
            cp[idx] = (tag, struct.unpack(">HH", data[pos:pos + 4]))
            pos += 4
        elif tag == TAG_METHODHANDLE:
            cp[idx] = (tag, None)
            pos += 3
        elif tag in LEN_8_2SLOTS:
            cp[idx] = (tag, None)
            pos += 8
            idx += 1  # long/double занимают два слота
        else:
            raise ValueError(f"неизвестный тег {tag} @ {pos}")
        idx += 1
    out = {"utf8": [], "classes": [], "strings": [], "fieldrefs": [],
           "methodrefs": [], "ifacerefs": [], "nameandtype": []}
    for e in cp:
        if not e:
            continue
        tag, val = e
        if tag == TAG_UTF8:
            out["utf8"].append(val)
        elif tag == TAG_CLASS:
            if isinstance(val, tuple):
                cls = cp[val[0]]
                if cls and cls[0] == TAG_UTF8:
                    out["classes"].append(cls[1])
        elif tag == TAG_STRING:
            if isinstance(val, tuple):
                s = cp[val[0]]
                if s and s[0] == TAG_UTF8:
                    out["strings"].append(s[1])
        elif tag == TAG_FIELDREF:
            c, nt = val
            cls = cp[c]
            nat = cp[nt]
            if cls and nat and cls[0] == TAG_CLASS and nat[0] == TAG_NAMEANDTYPE:
                cname = cp[cls[1][0]]
                nname = cp[nat[1][0]]
                if cname and nname:
                    out["fieldrefs"].append(f"{cname[1]}.{nname[1]}")
        elif tag == TAG_METHODREF:
            c, nt = val
            cls = cp[c]
            nat = cp[nt]
            if cls and nat and cls[0] == TAG_CLASS and nat[0] == TAG_NAMEANDTYPE:
                cname = cp[cls[1][0]]
                ndesc = cp[nat[1][0]]
                ndd = cp[nat[1][1]]
                if cname and ndesc and ndd:
                    out["methodrefs"].append(f"{cname[1]}.{ndesc[1]}:{ndd[1]}")
        elif tag == TAG_IFACEMETHODREF:
            c, nt = val
            cls = cp[c]
            nat = cp[nt]
            if cls and nat and cls[0] == TAG_CLASS and nat[0] == TAG_NAMEANDTYPE:
                cname = cp[cls[1][0]]
                nname = cp[nat[1][0]]
                if cname and nname:
                    out["ifacerefs"].append(f"{cname[1]}.{nname[1]}")
    return out


def main():
    mode = "--strings" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    jar = args[0]
    zf = zipfile.ZipFile(jar)
    classes = [n for n in zf.namelist() if n.endswith(".class")]
    print(f"# JAR: {jar} — классов: {len(classes)}")
    for n in sorted(classes):
        try:
            cp = parse_constant_pool(zf.read(n))
        except (ValueError, struct.error) as e:
            print(f"\n## {n}: ОШИБКА РАЗБОРА: {e}")
            continue
        print(f"\n## {n}")
        if mode:
            seen = []
            for s in cp["strings"]:
                if s not in seen:
                    seen.append(s)
            for s in seen:
                print(f"  STR: {s}")
        else:
            for c in sorted(set(cp["classes"])):
                print(f"  CLASS: {c}")
            for s in sorted(set(cp["strings"])):
                print(f"  STR: {s}")
            for f in sorted(set(cp["fieldrefs"])):
                print(f"  FIELD: {f}")
            for m in sorted(set(cp["methodrefs"]))[:40]:
                print(f"  METHOD: {m}")


if __name__ == "__main__":
    main()
