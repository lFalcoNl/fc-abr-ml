#!/usr/bin/env python3
"""Three schemes of the base article drawn with Graphviz dot (not matplotlib):
  fig01_controller_gv  - structure of the FC-ABR controller with the feedback loop through the player and the network;
  fig02_decision_gv    - flowchart of one decision in two columns (start/end terminators, decision diamonds,
                         connectors A/B; no feedback line: the next decision repeats the chart for k + 1);
  fig04_protocol_gv    - experimental protocol: numbered steps 1-8, roles (rows) and the replay loop (dashed; the gap
                         between rows 2 and 3 is doubled so that the dashed edge is clearly visible).
Black on white, one line width, no fills, no bold or decorative lines; dashed only for the replay loop of fig04.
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
  meas  [label="Вимірювання\nсегмента k − 1: розмір,\nчас завантаження, RTT"];
  feat  [label="28 стандартизованих\nознак"];
  net   [label="Нейромережевий\nпрогнозувальник\n28-256-256-180\nі калібрування:\n15 рівнів розподілу\n× 12 горизонтів"];
  scen  [label="Сценарії\nP05, P20, P50\n(траєкторії 128 с)"];
  plan  [label="Планувальник\nз моделлю програвача:\nцільова функція (4),\nсереднє з вагами (5)"];
  ramp  [label="Правило розгону (6),\nk = 2, …, 8:\nw = (0,2; 0,3; 0,5),\nκ₁ = 0"];
  pick  [label="Рівень якості\nсегмента k\nі режим fastSwitch"];
  player[label="Програвач dash.js\n(додане правило ABR)"];
  link  [label="Мережа: фрагмент\nтраси Puffer\nу mahimahi"];
  state [label="Стан програвача:\nбуфер, стан\nвідтворення,\nрівень якості"];
  fb [shape=plaintext, style="", height=0.2, margin="0,0", label="зворотний зв’язок:\nнове вимірювання"];
  {rank=same; meas; fb; player; link}
  {rank=same; feat; state}
  {rank=same; net; pick}
  {rank=same; scen; plan; ramp}
  meas -> feat -> net -> scen;
  scen -> plan;
  plan -> ramp [dir=back];
  pick -> plan [dir=back];
  player -> pick [dir=back];
  meas -> fb [dir=back]; fb -> player [dir=none];
  player -> link [dir=both];
  state -> player [dir=back];
  plan -> state [dir=back];
}
'''

DECISION = r'''digraph decision {
''' + HEAD + r'''
  rankdir=TB; nodesep=0.16; ranksep=0.14; splines=ortho;
  graph [fontsize=9]; node [fontsize=9, margin="0.06,0.03"]; edge [fontsize=9];
  start [label="Рішення\nдля сегмента k", style="rounded"];
  k0    [label="k = 0?", shape=diamond, margin="0.02,0.02"];
  r3    [label="Рівень якості 3\n(730 кбіт/с, типовий\nдля dash.js)"];
  hist  [label="До історії: розмір,\nчас завантаження і RTT\nсегмента k − 1; 28 ознак"];
  fc    [label="Імовірнісний прогноз\nі калібрування"];
  sc    [label="Сценарії P05, P20, P50\n(посекундно, 128 с)"];
  k2    [label="k = 2\nі умова (6)?", shape=diamond, fixedsize=true, width=1.45, height=0.55];
  flag  [label="Увімкнути\nрозгін"];
  act   [label="Розгін увімкнено, k ≤ 8\nі сегмент k − 1 на рівні якості 3?", shape=diamond, fixedsize=true, width=3.6, height=0.62];
  wr    [label="w = (0,2; 0,3; 0,5),\nκ₁ = 0 у (5)"];
  wb    [label="w = (0,5; 0,3; 0,2),\nκ₁ = κ у (5)"];
  play  [label="Відтворення\nпочалося?", shape=diamond, fixedsize=true, width=1.5, height=0.55];
  fs2   [label="Два пошуки: fastSwitch\nувімкнено і вимкнено"];
  fs1   [label="Один пошук:\nfastSwitch увімкнено"];
  loop  [label="Для кожного рівня якості r і сценарію j: план із 7 сегментів\n(перший на рівні r, наступні 6 жадібно, зміна щонайбільше на 2 рівні);\nJ за (4), V(r) за (5); за двох пошуків береться більша з двох V(r);\nвибір r з найбільшою V(r) (за рівності нижчий)"];
  req   [label="Запит сегмента k у dash.js, коли він уміщується в буфер\n(рівень якості і режим fastSwitch), без переривання"];
  end   [label="Кінець рішення", style="rounded"];
  ca1 [label="А", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  ca2 [label="А", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  cb1 [label="Б", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  cb2 [label="Б", shape=circle, width=0.3, height=0.3, fixedsize=true, margin=0];
  start -> k0 [weight=10];
  k0 -> r3 [taillabel="так", labeldistance=1.1, labelangle=80];
  r3 -> cb1;
  k0 -> hist [weight=10, taillabel="ні", labeldistance=1.35, labelangle=-70];
  hist -> fc -> sc -> k2 [weight=10];
  k2 -> flag [taillabel="так", labeldistance=1.1, labelangle=80];
  k2 -> ca1 [weight=10, taillabel="ні", labeldistance=1.35, labelangle=-70];
  flag -> ca1;
  ca2 -> act [weight=10];
  act -> wr [taillabel="так", labeldistance=1.5, labelangle=-60];
  act -> wb [taillabel="ні", labeldistance=1.2, labelangle=60];
  wr -> play; wb -> play;
  play -> fs2 [taillabel="так", labeldistance=1.5, labelangle=-60];
  play -> fs1 [taillabel="ні", labeldistance=1.2, labelangle=60];
  fs1 -> loop; fs2 -> loop;
  loop -> req [weight=10];
  cb2 -> req;
  req -> end [weight=10];
  {rank=same; start; ca2}
  {rank=same; k0; r3; act}
  {rank=same; hist; cb1; wr; wb}
  {rank=same; fc; play}
  {rank=same; sc; fs1; fs2}
  {rank=same; k2; flag; loop}
  {rank=same; ca1; req}
  {rank=same; cb2; req}
  {rank=same; end}
}
'''

PROTOCOL = r'''digraph protocol {
''' + HEAD + r'''
  rankdir=TB; nodesep=0.12; ranksep=0.22; splines=ortho;
  graph [fontsize=9]; node [fontsize=9, margin="0.04,0.03", style=""]; edge [fontsize=9];
  ra [shape=plaintext, label="Підготовка\l"];
  rb [shape=plaintext, label="Виконання\l(результати\lзакрито)\l"];
  rc [shape=plaintext, label="Перевірка\lй аналіз\l"];
  s0 [label="Траси Puffer\n2025–2026 рр."];
  s1 [label="1. Фіксація протоколу:\nгіпотези, допуски,\nкритерій, правила\nобробки сеансів, код,\nконтрольні суми"];
  s2 [label="2. Випадковий відбір\n10 місяців і 6000\nфрагментів трас\n(3000 повільних +\n3000 нормальних)"];
  s3a [label="3б. Браузер:\nChrome for Testing,\ndash.js, mahimahi\n(30 000 сеансів)"];
  s3b [label="3а. Трасовий\nсимулятор:\nті самі\nфрагменти трас"];
  s4 [label="4. Збирання\nжурналів сеансів\n(без перегляду)", width=1.4];
  s5 [label="5. Журнали\nповні?", shape=diamond, margin="0.0,0.0"];
  s6 [label="6. Розкриття\nрезультатів\n(один раз)"];
  s7 [label="7. Повторні\nвибірки, запас\nнадійності h,\nпоправка Холма"];
  s8 [label="8. Висновок\nза критерієм", style="rounded", margin="0.08,0.04"];
  ra -> rb [style=invis, weight=100]; rb -> rc [style=invis, weight=100, minlen=2];
  ra -> s1 [style=invis];
  s1 -> s2;
  s2 -> s0 [dir=back];
  s2 -> s3a; s2 -> s3b;
  s3a -> s4 [minlen=2]; s3b -> s4 [minlen=2];
  s4 -> s5;
  s5 -> s6 [taillabel="так", labeldistance=1.1, labelangle=80];
  s5 -> s3a [style=dashed, constraint=false, taillabel="ні", labeldistance=1.3, labelangle=40];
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
