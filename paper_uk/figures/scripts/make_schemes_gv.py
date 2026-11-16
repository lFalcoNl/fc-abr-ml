#!/usr/bin/env python3
"""Three schemes of the base article drawn with Graphviz dot (not matplotlib):
  fig01_controller_gv  - structure of the FC-ABR controller with the feedback loop through the player and the network;
  fig02_decision_gv    - flowchart of one decision in two columns of equal height (decision diamonds, connectors A/B,
                         feedback loop to the next segment along the bottom and the left side);
  fig04_protocol_gv    - experimental protocol: numbered steps 1-8, roles (rows) and the replay loop (dashed; the gap
                         between rows 2 and 3 is doubled so that the dashed edge is clearly visible).
Ukrainian labels, Liberation Serif (metrics of Times New Roman), 9 pt in all three schemes (as in the charts).
Each scheme is laid out at its natural size and inserted in src/article_src.md at exactly that width (the natural
widths printed below; all fit the 17 cm text width), so 9 pt prints as 9 pt. Output: ../<name>.svg and ../<name>.png (300 dpi, 256 colours).
Requires the graphviz package (apt-get install -y graphviz).
Usage: cd paper_uk/figures/scripts && python3 make_schemes_gv.py
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent  # paper_uk/figures
FONT = "Liberation Serif"

HEAD = f'''
  graph [fontname="{FONT}", fontsize=10, nodesep=0.22, ranksep=0.30, pad=0.04, margin=0, bgcolor="white", newrank=true];
  node  [fontname="{FONT}", fontsize=10, shape=box, style="filled", fillcolor="white", color="black", penwidth=0.9,
         margin="0.08,0.04", height=0.36];
  edge  [fontname="{FONT}", fontsize=9, color="black", penwidth=0.9, arrowsize=0.6];
'''

CONTROLLER = r'''digraph controller {
''' + HEAD + r'''
  rankdir=LR; nodesep=0.25; ranksep=0.42; splines=ortho;
  graph [fontsize=9]; node [fontsize=9]; edge [fontsize=9];
  meas  [label="Вимірювання\nзавантаження:\nрозмір, час, RTT"];
  feat  [label="28 ознак\n(стандартизованих)"];
  net   [label="Нейромережевий\nпрогнозувальник\n28-256-256-180\nі калібрування", fillcolor="gray88"];
  scen  [label="15 рівнів розподілу\n× 12 горизонтів;\nсценарії P05,\nP20, P50 (128 с)"];
  plan  [label="Планувальник\nз моделлю\nпрогравача:\nцільова функція (4),\nваги (5)", fillcolor="gray88"];
  ramp  [label="Правило розгону (6),\nk = 2, …, 8:\nw = (0,2; 0,3; 0,5),\nκ₁ = 0", style="filled,dashed"];
  pick  [label="Рівень якості\nсегмента k\nі режим\nfastSwitch"];
  player[label="Програвач\ndash.js\n(власне\nправило ABR)"];
  link  [label="Мережа:\nтраса Puffer\nу mahimahi"];
  state [label="Стан\nпрогравача:\nбуфер,\nрівень якості"];
  {rank=same; meas; fb; link}
  {rank=same; feat; player}
  {rank=same; net; pick; state}
  {rank=same; scen; plan; ramp}
  meas -> feat -> net -> scen;
  scen -> plan;
  plan -> ramp [dir=back, style=dashed];
  pick -> plan [dir=back];
  player -> pick [dir=back];
  fb [shape=plaintext, style="", height=0.2, margin="0,0", label="зворотний\nзв’язок через\nнове\nвимірювання"];
  meas -> fb [dir=back, penwidth=2.2]; fb -> link [dir=none, penwidth=2.2];
  link -> player [dir=both, constraint=false];
  state -> player [dir=back];
  plan -> state [dir=back];
}
'''

DECISION = r'''digraph decision {
''' + HEAD + r'''
  rankdir=TB; nodesep=0.16; ranksep=0.10; splines=ortho;
  graph [fontsize=9]; node [fontsize=9, margin="0.06,0.03"]; edge [fontsize=9];
  start [label="Рішення\nдля сегмента k", style="rounded,filled", fillcolor="gray88"];
  k0    [label="k = 0?", shape=diamond, margin="0.02,0.02"];
  r3    [label="Рівень якості 3\n(730 кбіт/с)"];
  hist  [label="До історії: розмір,\nчас і RTT сегмента\nk − 1; 28 ознак"];
  fc    [label="Імовірнісний прогноз\nі калібрування"];
  sc    [label="Сценарії P05, P20, P50\n(128 с, останній RTT)"];
  k2    [label="k = 2\nі умова (6)?", shape=diamond, fixedsize=true, width=1.45, height=0.55];
  flag  [label="Розгін\nувімкнено"];
  act   [label="Розгін, k ≤ 8, початковий\nрівень якості?", shape=diamond, fixedsize=true, width=2.7, height=0.56];
  wr    [label="w = (0,2; 0,3; 0,5),\nκ₁ = 0 у (5)"];
  wb    [label="w = (0,5; 0,3; 0,2),\nκ₁ = κ у (5)"];
  play  [label="Відтворення\nпочалося?", shape=diamond, fixedsize=true, width=1.5, height=0.55];
  fs2   [label="Два пошуки: fastSwitch\nувімкнено і вимкнено"];
  fs1   [label="Один пошук:\nfastSwitch увімкнено"];
  loop  [label="Для кожного рівня якості r і сценарію j: план із 7 сегментів\n(перший на рівні r, далі 6 кроків зі зміною до 2 рівнів);\nJ за (4), V(r) за (5); вибір r з найбільшою V(r)\n(за рівності нижчий)"];
  buf   [label="Буфер уміщує\nще один сегмент?", shape=diamond, fixedsize=true, width=1.9, height=0.62];
  wait  [label="Очікування\n(буфер\nзменшується)"];
  req   [label="Запит сегмента k у dash.js\nбез переривання;\nперехід до сегмента k + 1", style="rounded,filled", fillcolor="gray88", margin="0.12,0.04"];
  ca1 [label="А", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  ca2 [label="А", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  cb1 [label="Б", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  cb2 [label="Б", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  start -> k0 [weight=10];
  k0 -> r3 [taillabel="так", labeldistance=1.1, labelangle=80];
  r3 -> cb1;
  k0 -> hist [taillabel="ні", labeldistance=1.35, labelangle=-70];
  hist -> fc -> sc -> k2 [weight=10];
  k2 -> flag [taillabel="так", labeldistance=1.1, labelangle=80];
  k2 -> ca1 [weight=10, taillabel="ні", labeldistance=1.35, labelangle=-70];
  flag -> ca1;
  ca2 -> act;
  act -> wr [taillabel="так", labeldistance=1.5, labelangle=-35];
  act -> wb [taillabel="ні", labeldistance=1.5, labelangle=-35];
  wr -> play; wb -> play;
  play -> fs2 [taillabel="так", labeldistance=1.3, labelangle=-55];
  play -> fs1 [taillabel="ні", labeldistance=1.5, labelangle=-35];
  fs2 -> loop; fs1 -> loop;
  loop -> buf;
  cb2 -> buf;
  buf -> req [taillabel="так", labeldistance=1.2, labelangle=-60];
  buf -> wait [taillabel="ні", labeldistance=1.1, labelangle=80];
  wait -> buf;
  fbT [shape=point, width=0.02, height=0.02, label="", penwidth=0, style=filled, fillcolor=black, color=black];
  fbL [shape=point, width=0.02, height=0.02, label="", penwidth=0, style=filled, fillcolor=black, color=black];
  fbR [shape=point, width=0.02, height=0.02, label="", penwidth=0, style=filled, fillcolor=black, color=black];
  fbT -> start [penwidth=2.2, tailclip=false];
  fbT -> fbL [dir=none, penwidth=2.2, tailclip=false, headclip=false];
  fbL -> fbR [dir=none, penwidth=2.2, tailclip=false, headclip=false];
  req -> fbR [dir=none, penwidth=2.2, headclip=false, weight=20];
  {rank=same; fbT; start; ca2; act}
  {rank=same; k0; r3; wr; wb}
  {rank=same; hist; cb1; play}
  {rank=same; fc; fs2; fs1}
  {rank=same; sc; loop}
  {rank=same; k2; flag; cb2; buf; wait}
  {rank=same; ca1; req}
  {rank=same; fbL; fbR}
  ca1 -> req [style=invis];
}
'''

PROTOCOL = r'''digraph protocol {
''' + HEAD + r'''
  rankdir=TB; nodesep=0.16; ranksep=0.22; splines=ortho;
  graph [fontsize=9]; node [fontsize=9, margin="0.04,0.03"]; edge [fontsize=9];
  ra [shape=plaintext, style="", label="Підготовка\l(до відбору\lданих)\l"];
  rb [shape=plaintext, style="", label="Виконання\l(показники\lзакрито)\l"];
  rc [shape=plaintext, style="", label="Перевірка\lй аналіз\l(один раз)\l"];
  s0 [label="Траси Puffer:\n10 місяців\n2025–2026 рр.", style="rounded,filled", fillcolor="gray88", margin="0.12,0.05"];
  s1 [label="1. Протокол і фіксація:\nгіпотези, допуски, критерій,\nкод, контрольні суми"];
  s2 [label="2. Випадковий\nвідбір 6000\nфрагментів трас\n(3000 + 3000)"];
  s3a [label="3а. Браузер: Chromium,\ndash.js, mahimahi\n(30 000 сеансів)"];
  s3b [label="3б. Трасовий\nсимулятор:\nті самі\nфрагменти трас"];
  s4 [label="4. Журнали\nсеансів\n(без перегляду)"];
  s5 [label="5. Усі\nжурнали?", shape=diamond, margin="0.0,0.0"];
  s6 [label="6. Розкриття\n(один раз)"];
  s7 [label="7. Повторні\nвибірки, запас\nнадійності h,\nпоправка Холма"];
  s8 [label="8. Висновок\nза критерієм", style="rounded,filled", fillcolor="gray88", margin="0.12,0.05"];
  ra -> rb [style=invis, weight=100]; rb -> rc [style=invis, weight=100, minlen=2];
  ra -> s1 [style=invis];
  s1 -> s2;
  s2 -> s0 [dir=back];
  s2 -> s3a; s2 -> s3b;
  s3a -> s4 [minlen=2]; s3b -> s4 [minlen=2];
  s4 -> s5;
  s5 -> s6 [taillabel="так", labeldistance=1.1, labelangle=80];
  s5 -> s3a [style=dashed, penwidth=1.2, constraint=false, taillabel="ні", labeldistance=1.3, labelangle=40];
  s6 -> s7 -> s8;
  {rank=same; ra; s1; s2; s0}
  {rank=same; rb; s3a; s3b}
  s3b -> s3a [style=invis]; rb -> s3b [style=invis];
  {rank=same; rc; s4; s5; s6; s7; s8}
  rc -> s4 [style=invis];
}
'''


def render(name: str, src: str) -> None:
    dot = OUT / f"{name}.dot"
    dot.write_text(src, encoding="utf-8")
    subprocess.run(["dot", "-Tsvg", str(dot), "-o", str(OUT / f"{name}.svg")], check=True)
    png = OUT / f"{name}.png"
    subprocess.run(["dot", "-Tpng", "-Gdpi=300", str(dot), "-o", str(png)], check=True)
    dot.unlink()
    svg = (OUT / f"{name}.svg").read_text(encoding="utf-8")
    w_pt, h_pt = (float(x) for x in re.search(r'width="([\d.]+)pt" height="([\d.]+)pt"', svg).groups())
    im = Image.open(png).convert("RGB")
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(png, dpi=(300, 300), optimize=True)
    print(f"wrote {name}: natural size {w_pt / 72 * 2.54:.2f} x {h_pt / 72 * 2.54:.2f} cm, png {im.size}, "
          f"{png.stat().st_size} B")


if __name__ == "__main__":
    render("fig01_controller_gv", CONTROLLER)
    render("fig02_decision_gv", DECISION)
    render("fig04_protocol_gv", PROTOCOL)
