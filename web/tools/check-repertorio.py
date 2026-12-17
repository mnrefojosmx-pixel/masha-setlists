#!/usr/bin/env python3
"""Compara los títulos del generador de setlists (RAW) con el repertorio público de la web (S).
Uso: python3 web/tools/check-repertorio.py [generador.html]
Por defecto lee el index.html del generador en la raíz del repo. Sale con código 1 si hay diferencias."""
import re, sys, os, unicodedata
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
gen = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "index.html"), encoding="utf-8").read()
rep = open(os.path.join(root, "web", "repertorio", "index.html"), encoding="utf-8").read()
norm0 = lambda t: unicodedata.normalize("NFC", t).strip().lower().replace("’", "'")
# Grafías distintas a propósito (web → generador). Agregar aquí si se cambia un título a propósito.
ALIAS = {"água de beber": "agua de beber", "how deep is your love": "how deep is your love (bee gees)",
         "music sounds better with you": "music sounds better", "recado bossa nova": "recado",
         "softly, as in a morning sunrise": "softly as in a morning sunrise", "straight, no chaser": "straight no chaser",
         "well, you needn't": "well you needn't", "cuando vuelva a tu lado": "what a difference a day made",
         "how deep is your love (scary pockets)": "how deep is your love (bee gees)"}
norm = lambda t: ALIAS.get(norm0(t), norm0(t))
raw = gen[gen.index("const RAW"):]
raw = raw[:raw.index("];")]
g = {norm(m) for m in re.findall(r'^\s*\["((?:[^"\\]|\\.)*)"', raw, flags=re.M)}
sb = rep[rep.index("const S="):]
sb = sb[:sb.index("];")]
r = set()
for arr in re.findall(r's:\[(.*?)\]', sb, flags=re.S):
    r |= {norm(t) for t in re.findall(r'"((?:[^"\\]|\\.)*)"', arr)}
solo_gen, solo_rep = sorted(g - r), sorted(r - g)
print(f"Generador: {len(g)} títulos · Web: {len(r)} títulos")
if solo_gen: print("En el generador y NO en la web:", *solo_gen, sep="\n  ")
if solo_rep: print("En la web y NO en el generador:", *solo_rep, sep="\n  ")
sys.exit(1 if (solo_gen or solo_rep) else 0)
