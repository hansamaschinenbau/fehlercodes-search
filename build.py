#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut daten.json aus den Herstellerlisten (FPT-Excel + BODAS-PDF)."""
import xlrd, json, re, subprocess, os
from collections import defaultdict

UP = "/mnt/user-data/uploads"

# ---------------------------------------------------------------- FPT (Excel)
def lade_xls(path, quelle, system):
    wb = xlrd.open_workbook(path); sh = wb.sheet_by_index(0)
    HR = 0
    for r in range(8):
        if any(str(sh.cell_value(r, c)).strip().lower() == "name" for c in range(sh.ncols)):
            HR = r; break
    hdr = [str(sh.cell_value(HR, c)).strip() for c in range(sh.ncols)]
    gi = lambda n: hdr.index(n) if n in hdr else None
    C = {k: gi(k) for k in ["Name","Title","DTC","Component","OBDCode","General Remark",
        "Test Condition","Fault Detection","Defect Debouncing","Fault Healing","System Reaction",
        "Failure Cause","Failure Repair","Classification","Error Class","Priority",
        "Performance Limiter","SVS","MIL","Erasing Memory","DTCM & DTCMLo","DTC SAE (SPN-FMI)"]}
    out = []
    for r in range(HR+1, sh.nrows):
        g = lambda k: str(sh.cell_value(r, C[k])).strip() if C.get(k) is not None else ""
        if not g("Name"): continue
        dtc, sae, hexd = g("DTC"), g("DTC SAE (SPN-FMI)"), g("DTCM & DTCMLo")
        spnfmi = dtc if re.match(r"^\d+-\d+$", dtc) else (sae if re.match(r"^\d+-\d+$", sae) else "")
        hx = hexd if re.match(r"^[0-9A-Fa-f]{6}$", hexd) else ""
        if not hx and re.match(r"^[0-9A-Fa-f]{1,4}-[0-9A-Fa-f]{1,2}$", dtc):
            b, s = dtc.split("-"); hx = (b.zfill(4) + s.zfill(2))
        spn = fmi = None
        if spnfmi:
            a, b = spnfmi.split("-"); spn, fmi = int(a), int(b)
        obd = g("OBDCode")
        out.append({"quelle": quelle, "system": system, "name": g("Name"),
            "spn": spn, "fmi": fmi, "spnfmi": spnfmi, "hex": hx.upper(),
            "obd": obd.split("\n")[0].strip() if obd else "",
            "obd_text": " ".join(obd.split("\n")[1:]).strip() if "\n" in obd else "",
            "titel": g("Title"), "komponente": g("Component"), "hinweis": g("General Remark"),
            "pruefbedingung": g("Test Condition"), "erkennung": g("Fault Detection"),
            "entprellung": g("Defect Debouncing"), "heilung": g("Fault Healing"),
            "reaktion": g("System Reaction"), "ursache": g("Failure Cause"),
            "massnahme": g("Failure Repair"), "klasse": g("Classification"),
            "errorclass": g("Error Class"), "prio": g("Priority"),
            "perflim": g("Performance Limiter"), "svs": g("SVS").split("\n")[0],
            "mil": g("MIL"), "loeschen": g("Erasing Memory")})
    return out

# ----------------------------------------------------------------- BODAS (PDF)
CODE_ROW  = re.compile(r'^\s+(0x[0-9A-Fa-f]{4})\s{2,}(\S.*?)?\s{2,}(yes|no)\b(.*)$')
PARAM_ROW = re.compile(r'^\s{3,}(\d{1,2})\s{2,}((?:7F[0-9A-F]{3}|group-)?)\s*(\d{1,2})\s{2,}(\S+)\s{2,}(\S.*)$')
HDR_PARAM = re.compile(r'Bodas.*J1939.*J1939.*Component')
HDR_CODE  = re.compile(r'Error Code\s+Description\s+Save to')
CHAPTER   = re.compile(r'^\s{0,8}[A-Z][\w/ ()-]{2,40}\s:\s')
HDR_FRAG  = re.compile(r'^\s*(Bodas|Service Error|Parameters|Error Code|Description|Save to|'
                       r'EEPROM|Reaction Group|J1939 Diagnos|Bodas Service)\b')
NOISE     = re.compile(r'MSITStore|file:///|^\s*Page \d+|ASopen_Documentation')
COLNAMES  = ["Bodas","J1939","J1939","Component","Error","Condition","Healing",
             "Debounce","Initial","Start","Error","Healing"]
FIELDS    = ["param","spn","fmi","komponente","symptom","bedingung","heilung",
             "entprellmethode","initialzustand","startverzoegerung","entprellzeit","heilzeit"]
STOER = ["Always: Error symptom is always monitored", "Alw Err sym alw mon",
         "Always: Error symptom is monitored"]

def hdr_cols(h):
    pos, idx = [], 0
    for nm in COLNAMES:
        p = h.find(nm, idx)
        if p < 0: break
        pos.append(p); idx = p + len(nm)
    return pos if len(pos) >= 5 else None

def zones_of(rows):
    rows = [r for r in rows if r.strip()]
    if not rows: return []
    w = max(len(r) for r in rows); pad = [r.ljust(w) for r in rows]
    z, i = [], 0
    while i < w:
        if all(p[i] == " " for p in pad):
            j = i
            while j < w and all(p[j] == " " for p in pad): j += 1
            if j - i >= 2: z.append((i, j))
            i = j
        else: i += 1
    return z

def cut(line, b):
    return [line[p:(b[i+1] if i+1 < len(b) else len(line))].strip() if p < len(line) else ""
            for i, p in enumerate(b)]

def entwirre(s):
    """Nachbarspalte, die in den Symptomtext gerutscht ist, Token fuer Token entfernen."""
    for phrase in STOER:
        st, toks, out, i = phrase.split(), s.split(), [], 0
        for t in toks:
            if i < len(st) and t == st[i]: i += 1
            else: out.append(t)
        if i == len(st): s = " ".join(out)
    return re.sub(r"\s+", " ", s).strip()

def lade_bodas(pdf):
    txt = "bodas.txt"
    subprocess.run(["pdftotext", "-layout", pdf, txt], check=True)
    raw = open(txt, encoding="utf-8", errors="replace").read().split("\n")
    L = ["" if NOISE.search(x) else x.rstrip() for x in raw]

    sections = defaultdict(list); order, meta = [], {}
    cur_code = cur_hdr = None; page = 0
    for n, l in enumerate(L):
        if "\x0c" in raw[n]: page += 1
        m = CODE_ROW.match(l)
        if m:
            code = m.group(1).upper()
            if code not in meta:
                rest = m.group(4); sp = re.search(r'\b(7F[0-9A-F]{3})\b', rest)
                desc = (m.group(2) or "").strip()
                for k in range(n+1, min(n+6, len(L))):
                    s = L[k]
                    if not s.strip(): break
                    if PARAM_ROW.match(s) or HDR_PARAM.search(s) or HDR_CODE.search(s): break
                    seg = s[:62].strip()
                    if not seg: break
                    desc += " " + seg
                meta[code] = {"code": code, "beschreibung": re.sub(r"\s+", " ", desc).strip(),
                    "eeprom": m.group(3),
                    "reaktionsgruppe": (rest[:sp.start()] if sp else rest).strip(),
                    "spn": sp.group(1) if sp else "",
                    "lampen": " ".join((rest[sp.end():] if sp else "").split()[:8])}
                order.append(code)
            cur_code = code; continue
        if HDR_PARAM.search(l):
            c = hdr_cols(l)
            if c: cur_hdr = (n, tuple(c))
            continue
        if HDR_CODE.search(l) or CHAPTER.match(l) or HDR_FRAG.match(l): continue
        if cur_code and cur_hdr and l.strip():
            sections[(cur_code, cur_hdr, page)].append(l)

    params = defaultdict(list)
    for (code, hdr, _pg), rows in sections.items():
        hpos = list(hdr[1])
        firsts = [r for r in rows if PARAM_ROW.match(r)]
        if not firsts: continue
        ms = [PARAM_ROW.match(r) for r in firsts]
        med = lambda v: sorted(v)[len(v)//2]
        p_spn  = med([m.start(2) if m.group(2) else m.start(3) for m in ms])
        p_fmi  = med([m.start(3) for m in ms])
        p_komp = med([m.start(4) for m in ms])
        p_sym  = med([m.start(5) for m in ms])
        left = [0, max(1, p_spn-2), max(2, p_fmi-2), max(3, p_komp-2), max(4, p_sym-2)]
        z, prev, right = zones_of(rows), left[-1], []
        for p in hpos[5:]:
            cand = [x for x in z if prev < x[1] <= p + 3]
            v = (max(cand, key=lambda x: x[1])[0] + 1) if cand else p
            right.append(v if v > prev else prev + 1); prev = right[-1]
        b = left + right
        for k in range(1, len(b)):
            if b[k] <= b[k-1]: b[k] = b[k-1] + 1
        groups, cur = [], None
        for r in rows:
            if PARAM_ROW.match(r):
                if cur: groups.append(cur)
                cur = [cut(r, b)]
            elif cur is not None: cur.append(cut(r, b))
        if cur: groups.append(cur)
        for grp in groups:
            d = {f: re.sub(r"\s+", " ", " ".join(g[i] for g in grp if i < len(g) and g[i]).strip())
                 for i, f in enumerate(FIELDS)}
            d["spn"] = d["spn"].replace("group- SPN", "group-SPN").strip()
            d["symptom"] = entwirre(d["symptom"])
            if d["param"].isdigit(): params[code].append((hdr[0], d))

    out = []
    for c in order:
        ps = sorted(params.get(c, []), key=lambda x: (x[0], int(x[1]["param"])))
        seen, plist = set(), []
        for _, d in ps:
            if d["param"] in seen: continue
            seen.add(d["param"]); plist.append(d)
        plist.sort(key=lambda d: int(d["param"]))
        e = dict(meta[c]); e["parameter"] = plist; out.append(e)
    os.remove(txt)
    return out

# ------------------------------------------------------------------- Zusammenbau
def suchbegriffe(e):
    s = set()
    def add(*v):
        for x in v:
            if not x: continue
            x = str(x).strip().upper()
            s.add(x); s.add(re.sub(r"[\s\-_.]", "", x))
            if x.startswith("0X"): s.add(x[2:]); s.add(re.sub(r"[\s\-_.]", "", x[2:]))
    add(e.get("code"), e.get("hex"), e.get("obd"), e.get("kurzname"), e.get("spn"))
    h = e.get("hex", "")
    if h and re.fullmatch(r"[0-9A-F]+", h):
        add(h, h.lstrip("0"), "0X" + h, "0X" + h.lstrip("0"), str(int(h, 16)))
    spn, fmi = e.get("spn"), e.get("fmi")
    if isinstance(spn, int):
        add(str(spn), f"0x{spn:X}", f"{spn:X}")
        if isinstance(fmi, int):
            add(f"{spn:06X}-{fmi:02X}", f"{spn:05X}-{fmi:02X}")
    for p in e.get("parameter", []):
        add(f"{e['code']} {p['param']}")
    return sorted(x for x in s if x)

def main():
    alle = []
    for datei, quelle in [("FailureReaction_Codes_P1208V590_NEUSTE_VERSION.xls", "FPT P1208 V590"),
                          ("Failure_and_Reaction_Report_P1208V350_Neuste_einträge.xls", "FPT P1208 V323/V350")]:
        for m in lade_xls(f"{UP}/{datei}", quelle, "Motor EDC17C49"):
            e = {"id": f"{m['quelle']}|{m['spnfmi']}", "typ": "motor",
                 "system": m["system"], "quelle": m["quelle"], "code": m["spnfmi"],
                 "hex": m["hex"], "obd": m["obd"], "obd_text": m["obd_text"],
                 "spn": m["spn"], "fmi": m["fmi"], "kurzname": m["name"],
                 "titel": m["titel"], "komponente": m["komponente"], "ursache": m["ursache"],
                 "massnahme": m["massnahme"], "reaktion": m["reaktion"],
                 "pruefbedingung": m["pruefbedingung"], "erkennung": m["erkennung"],
                 "entprellung": m["entprellung"], "heilung": m["heilung"], "hinweis": m["hinweis"],
                 "klasse": m["klasse"], "errorclass": m["errorclass"], "prio": m["prio"],
                 "perflim": m["perflim"], "mil": m["mil"], "svs": m["svs"],
                 "loeschen": m["loeschen"], "parameter": []}
            e["suche"] = suchbegriffe(e); alle.append(e)

    for b in lade_bodas(f"{UP}/DRC_Bodas_Fehlercodes.pdf"):
        code = b["code"].replace("0X", "0x")
        e = {"id": f"BODAS|{code}", "typ": "bodas",
             "system": "Fahrzeugrechner BODAS RC", "quelle": "Bosch Rexroth BODAS (ASopen)",
             "code": code, "hex": "", "obd": "", "obd_text": "", "spn": b["spn"], "fmi": None,
             "kurzname": "", "titel": b["beschreibung"], "komponente": "", "ursache": "",
             "massnahme": "", "reaktion": b["reaktionsgruppe"], "pruefbedingung": "",
             "erkennung": "", "entprellung": "", "heilung": "", "hinweis": "", "klasse": "",
             "errorclass": "", "prio": "", "perflim": "", "mil": b["lampen"], "svs": "",
             "loeschen": "EEPROM: " + b["eeprom"], "parameter": b["parameter"]}
        e["suche"] = suchbegriffe(e); alle.append(e)

    alle = [{k: v for k, v in e.items() if v not in ("", None, [], {})} for e in alle]
    json.dump(alle, open("daten.json", "w"), ensure_ascii=False, separators=(",", ":"))
    print(f"daten.json: {len(alle)} Einträge, {os.path.getsize('daten.json')//1024} KB")
    for q in sorted({e["quelle"] for e in alle}):
        print(f"  {q:32} {sum(1 for e in alle if e['quelle']==q):5}")
    print("  BODAS-Parameter:", sum(len(e.get("parameter", [])) for e in alle))

if __name__ == "__main__":
    main()
