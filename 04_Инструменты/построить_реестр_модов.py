#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: построить_реестр_модов.py

ВХОД:  папка с JAR серверного пака (по умолчанию work/raw/serverpack/extracted/mods),
       клиентский modlist.html (имена+авторы), manifest.json (projectID/fileID).
ВЫХОД: 01_Сборка/реестр_модов.md (таблица, отсортирована по размеру JAR по возрастанию),
       04_Инструменты/кэш/реестр.json (машиночитаемый кэш).
ФУНКЦИЯ: для каждого JAR читает META-INF/mods.toml (modid, version, displayName),
       сопоставляет имя из modlist.html и projectID из manifest.json, сортирует
       по размеру файла и строит реестр. Порядок в реестре = порядок разбора модов.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

# --- Пути ---
MODS_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "/home/z/my-project/work/raw/serverpack/extracted/mods")
MODLIST = Path("/home/z/my-project/work/raw/modpack/extracted/modlist.html")
MANIFEST = Path("/home/z/my-project/work/raw/modpack/extracted/manifest.json")
REPO = Path("/home/z/my-project/repo")
OUT_MD = REPO / "01_Сборка" / "реестр_модов.md"
OUT_JSON = REPO / "04_Инструменты" / "кэш" / "реестр.json"


def norm(s: str) -> str:
    """Нормализация строки для сопоставления: только строчные буквоцифры."""
    return re.sub(r"[^a-z0-9]", "", s.lower())


# Псевдонимы: слаг CurseForge (norm) → подстрока в нормализованном имени JAR.
# Нужны там, где имя JAR/modid не совпадает со слагом (уточнено вручную по содержимому mods/).
SLUG_ALIASES = {
    "ironsspellsnspellbooks": "ironsspellbooks",
    "endremastered": "endrem",
    "createindustry": "tfmg",
    "macawsbridges": "mcwbridges",
    "thetwilightforest": "twilightforest",
    "cfmrefurbishedcircuitbreaker": "cfmcircuitbreaker",
    "createsteamnrails": "steamrails",
    "createdesigndecor": "designdecor",
    "whendungeonsarise": "dungeonsarise",
    "createpatternschematics": "patternschematics",
    "paragliders": "paraglider",
    "ssr": "sparsestructuresreforged",
    "createmoltenvents": "moltenvents",
    "numismatics": "createnumismatics",
    "towersofthewildmodded": "totwmodded",
    "whendungeonsarisesvenseas": "dungeonsarise",  # seven seas
    "whendungeonsarisesseas": "dungeonsarise",  # seven seas (вариант нормы)
    "choicetheoremsoverhauledvillage": "ctov",
    "alexscavestorpedoes": "alexscavestorpedoes",
    "createdreamsdesires": "createdreamsndesires",
    "illageandspillagefinallyported": "illageandspillagerespillaged",
    "appliedenergistics2wirelessterminals": "ae2wtlib",
    "radiumreforged": "radium",
    "kubejs": "kubejsforge",
    "polymorphicenergistics": "polyeng",
    "clickableadvancements": "clickadv",
    "savageenderdragon": "dragonfight",
    "savagedragon": "dragonfight",
    "spiceoflifecarrotedition": "solcarrot",
    "detectedsetblockbegone": "dsbg",
    "justenoughresources": "jeresources",
    "mmmmmmmmmmmm": "dummmmmmy",
    "whataretheyupto": "watut",
    "dimensionaldungeons": "dimdungeons",
    "createdesignndecor": "designdecor",
    "justenoughresourcesjer": "justenoughresources",
    "selene": "moonlight",
    "apothicattributes": "apothicattributes",
    "corpsexcuriosapicompat": "corpsecurioscompat",
    "supermartijn642scorelib": "supermartijn642corelib",
    "supermartijn642sconfiglib": "supermartijn642configlib",
    "realmrpgfallenadventurers": "realmrpgskeletons",
    "almanaclib": "almanac",
    "cameramod": "cameraforge",
    "fusionconnectedtextures": "fusion125",
}


def read_mods_toml(zf: zipfile.ZipFile) -> dict:
    """Минимальный разбор mods.toml: modid, version, displayName, dependencies."""
    entry = None
    for name in ("META-INF/mods.toml", "META-INF/neoforge.mods.toml"):
        try:
            entry = zf.read(name).decode("utf-8", errors="replace")
            break
        except KeyError:
            continue
    if entry is None:
        return {}
    out = {"deps": []}
    # [[mods]] секция — берём первую
    m = re.search(r"\[\[mods\]\](.*?)(?=\n\[|\Z)", entry, re.S)
    if m:
        body = m.group(1)
        for key, pat in (("modId", r'modId\s*=\s*"([^"]+)"'),
                         ("version", r'version\s*=\s*"?([^"\n\]]+)"?'),
                         ("displayName", r'displayName\s*=\s*"([^"]+)"')):
            mm = re.search(pat, body)
            if mm:
                out[key] = mm.group(1).strip()
    # зависимости: modId= внутри [[dependencies.<id>]]
    for dm in re.finditer(r'modId\s*=\s*"([^"]+)"', entry):
        dep = dm.group(1)
        if dep != out.get("modId") and dep not in out["deps"]:
            out["deps"].append(dep)
    return out


def load_modlist() -> list:
    """Список (имя, автор, слаг) из modlist.html: <a href="…/slug">Имя (by автор)</a>."""
    html = MODLIST.read_text(encoding="utf-8")
    triples = re.findall(
        r'<a href="https://www\.curseforge\.com/minecraft/[^"]*/([^"/]+)">'
        r'([^<>]+?)\s+\(by\s+([^)]+)\)</a>', html)
    return [(name.strip(), author.strip(), slug.strip())
            for slug, name, author in triples]


def load_manifest() -> dict:
    """projectID → (fileID) из manifest.json; нормализованное имя → projectID."""
    d = json.loads(MANIFEST.read_text(encoding="utf-8"))
    return d


def main():
    modlist = load_modlist()
    manifest = load_manifest()
    # соответствие нормализованное имя → (projectID, fileID) из modlist+manifest:
    # modlist отсортирован по алфавиту и не содержит id — сопоставим по нормализации
    # имён из manifest нельзя (manifest без имён). Сопоставление jar↔modlist по префиксу.
    ml_norm = {norm(n): (n, a, s) for n, a, s in modlist}
    ml_slug = {norm(s): (n, a, s) for n, a, s in modlist}

    rows = []
    for jar in sorted(MODS_DIR.glob("*.jar")):
        size = jar.stat().st_size
        info = {}
        try:
            with zipfile.ZipFile(jar) as zf:
                info = read_mods_toml(zf)
        except zipfile.BadZipFile:
            info = {"error": "bad zip"}
        modid = info.get("modId", "?")
        version = info.get("version", "?")
        disp = info.get("displayName", "")
        rows.append({
            "jar": jar.name, "size": size, "modid": modid, "version": version,
            "displayName": disp, "modlist": "", "slug": "",
            "deps": info.get("deps", []),
            "status": "не разобран",
        })

    # --- Много-проходное ЭКСКЛЮЗИВНОЕ сопоставление JAR ↔ слаг modlist ---
    # Каждый слаг достаётся ровно одному JAR. Проходы от точного к грубому;
    # внутри прохода JAR с более длинным modid обрабатываются раньше.
    used = set()

    def assign(row, key):
        if key and key in ml_slug and key not in used:
            used.add(key)
            name, author, slug = ml_slug[key]
            row["slug"] = slug
            row["modlist"] = f"{name} ({author})"

    by_mid_desc = sorted(rows, key=lambda r: -len(norm(r["modid"])))
    # Проход 1: modid == слаг точно
    for r in by_mid_desc:
        assign(r, norm(r["modid"]))
    # Проход 2: вложенность modid в слаг (modid >= 8 симв.)
    for r in by_mid_desc:
        if r["slug"]:
            continue
        mid = norm(r["modid"])
        for key in ml_slug:
            if len(mid) >= 8 and mid in key and key not in used:
                assign(r, key)
                break
    # Проход 3: общий префикс 8 симв. (слаг >= 12 симв., длиннейший слаг первым)
    for r in by_mid_desc:
        if r["slug"]:
            continue
        mid = norm(r["modid"])
        cands = [k for k in ml_slug if len(k) >= 12 and k not in used
                 and len(mid) >= 8 and k[:8] == mid[:8]]
        if cands:
            assign(r, sorted(cands, key=len, reverse=True)[0])
    # Проход 4: имя JAR начинается со слага (без суффиксов loader'ов)
    for r in rows:
        if r["slug"]:
            continue
        jn = norm(Path(r["jar"]).stem)
        cands = [k for k in ml_slug if k not in used and len(k) >= 4
                 and jn.startswith(k.replace("neoforge", "").replace("forge", "")
                                   .replace("fabric", "").replace("quilt", "")
                                   .replace("universal", "").replace("mc", ""))]
        if cands:
            assign(r, sorted(cands, key=len, reverse=True)[0])
    # Проход 5: таблица ручных псевдонимов (норм-слаг → подстрока в имени JAR)
    for r in rows:
        if r["slug"]:
            continue
        jn = norm(Path(r["jar"]).stem)
        for slug_key, alias in SLUG_ALIASES.items():
            if alias in jn and slug_key in ml_slug and slug_key not in used:
                assign(r, slug_key)
                break
    rows.sort(key=lambda r: r["size"])

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    lines = ["# Реестр модов", "",
             "Порядок разбора = порядок строк (от меньшего JAR к большему).",
             f"Всего JAR в серверном паке: {len(rows)}. "
             f"Клиентских-only модов (в manifest, нет JAR в сервере): {len(modlist) - len(rows)}.",
             "Статус: `не разобран` / `полностью`.", "",
             "| № | JAR | modid | версия | Размер, КБ | Имя (автор) | Статус |",
             "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        disp = (r["modlist"] or r["displayName"] or r["jar"])[:60]
        lines.append(f"| {i} | {r['jar']} | {r['modid']} | {r['version']} | "
                     f"{r['size'] // 1024} | {disp} | {r['status']} |")
    lines += ["", "## Клиентские моды без JAR в серверном паке (только для клиента)", ""]
    matched_slugs = {norm(r["slug"]) for r in rows if r["slug"]}
    extra = [(n, a) for n, a, s in modlist if norm(s) not in matched_slugs]
    if extra:
        lines.append("| Имя | Автор |")
        lines.append("|---|---|")
        for n, a in extra:
            lines.append(f"| {n} | {a} |")
    else:
        lines.append("(не определено автоматически — см. manifest.json)")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"OK: {len(rows)} модов → {OUT_MD}")
    print(f"Кэш: {OUT_JSON}")


if __name__ == "__main__":
    main()
