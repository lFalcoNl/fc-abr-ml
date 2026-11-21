#!/usr/bin/env python3
"""Apply all audit fixes to unpacked/word/document.xml (asserted-count edits)."""
import re, sys

PATH = 'unpacked/word/document.xml'
xml = open(PATH, encoding='utf-8').read()
log = []

def rep(old, new, count=1, tag=''):
    global xml
    n = xml.count(old)
    assert n == count, f'[{tag}] expected {count} occurrence(s), found {n}: {old[:80]!r}'
    xml = xml.replace(old, new)
    log.append(f'{tag}: {count}x  {old[:60]!r} -> {new[:60]!r}')

# ============ FIX 1 (MAJOR F-01): Fig. 8 caption ============
rep('Performance gap of the proposed policy over the strongest classical baseline on each key metric '
    '(+36% QoE, +80% worst-case QoE, +68% buffer stability, +57% fewer stall seconds, +60% fewer stall events).',
    'Performance gap of the proposed policy over the strongest classical baseline on each key metric '
    '(+36% mean QoE, +80% less rebuffering, +68% fewer stall events, +57% better buffer stability, '
    '+60% higher bandwidth efficiency).',
    1, 'F-01 Fig8 caption')

# ============ FIX 3: Table 3 BOLA bitrate 4.34 -> 4.35 (+ body consistency) ============
rep('>4.34<', '>4.35<', 1, 'data-audit T3 cell')
rep('4.38 and 4.34 for RobustMPC', '4.38 and 4.35 for RobustMPC', 1, 'data-audit body')

# ============ FIX 6 (F-04): 3.8 s -> 3.75 s everywhere ============
rep('(3.8 s against a classical mean of 80.3 s)', '(3.75 s against a classical mean of 80.3 s)', 1, 'F-04 EN abstract')
rep('(3.8 s, a 95.3% reduction', '(3.75 s, a 95.3% reduction', 1, 'F-04 body')
rep('>3.8<', '>3.75<', 2, 'F-04 T3+T4 cells')
rep('до 3,8 с', 'до 3,75 с', 1, 'F-04 UA abstract')

# ============ FIX 7 (F-09): Mbps -> Mb/s in all w:t text ============
rep('Mean delivered bitrate, Mbps', 'Mean delivered bitrate, Mb/s', 1, 'F-09 T3 row label')
rep('QoE per Mbps ↑', 'QoE per Mb/s ↑', 1, 'F-09 T4 row label')
rep('QoE per delivered Mbps, left', 'QoE per delivered Mb/s, left', 1, 'F-09 Fig10 caption')
rep('bitrate of 3.71 Mbps against', 'bitrate of 3.71 Mb/s against', 1, 'F-09 body 1')
rep('QoE per delivered Mbps (1.12', 'QoE per delivered Mb/s (1.12', 1, 'F-09 body 2')

# ============ FIX F-11: QOE-AWARE -> QoE-AWARE in EN caps title ============
rep('QOE-AWARE', 'QoE-AWARE', 1, 'F-11 EN title')

# ============ FIX 9 (F-06 + F-10): Ukrainian polish ============
rep('який мінімізує ризик зупинок безпосередньо',
    'який безпосередньо мінімізує ризик зупинок', 1, 'F-10.5 word order')
rep('яка споживає 44 причинні ознаки',
    'яка отримує на вхід 44 каузальні ознаки', 1, 'F-10.4+3 споживає/причинні')
rep('тренд часу обігу',
    'тренд часу кругового проходження (RTT)', 1, 'F-10.1 RTT')
rep('Модель виконується причинно у браузері',
    'Модель працює в каузальному режимі в браузері', 1, 'F-10.3 каузальний режим')
rep('обмежені виміряною ємністю каналу',
    'обмежені виміряною пропускною здатністю каналу', 1, 'F-10.2 пропускна здатність')
rep('по вісім прихованих сідів на сценарій',
    'по вісім відкладених (held-out) сідів (фіксованих початкових значень генератора) на сценарій',
    1, 'F-06 held-out + gloss')
rep('за 4,56 мс на рішення повністю на клієнті',
    'витрачаючи 4,56 мс на ухвалення рішення, повністю на боці клієнта', 1, 'F-10.7')
rep('Чесно зафіксовано обмеження',
    'Відкрито зазначено обмеження', 1, 'F-10.6 register')
rep('статистично нерозрізненний паритет',
    'статистично значуща різниця відсутня', 1, 'F-10.8 collocation')
rep('Усі числа отримано детермінованим ізольованим прогоном',
    'Усі числові результати отримано детермінованим ізольованим запуском', 1, 'F-10.9 прогін')

# ============ FIX F-14: typographic apostrophes in Ukrainian ============
rep("п'ятьма", 'п’ятьма', 1, 'F-14 apostrophe 1')
rep("зобов'язань", 'зобов’язань', 1, 'F-14 apostrophe 2')

# ============ FIX 8 (F-08): literal underscores -> true subscripts ============
TOKENS = [
    ('a*_prev', 'a*', 'prev'),
    ('collapse_t', 'collapse', 't'),
    ('Δcong_t', 'Δcong', 't'),
    ('P_stall', 'P', 'stall'),
    ('R_max', 'R', 'max'),
    ('r_mid', 'r', 'mid'),
    ('b_max', 'b', 'max'),
    ('x_t,i', 'x', 't,i'),
    ('Q_t', 'Q', 't'),
    ('r_k', 'r', 'k'),
    ('s_i', 's', 'i'),
    ('h_t', 'h', 't'),
    ('P_t', 'P', 't'),
    ('R_n', 'R', 'n'),
    ('T_n', 'T', 'n'),
    ('τ_r', 'τ', 'r'),
    ('τ_t', 'τ', 't'),
    ('κ_t', 'κ', 't'),
    ('Â_t', 'Â', 't'),
]
TOKMAP = {t: (b, s) for t, b, s in TOKENS}
TOKPAT = re.compile('|'.join(re.escape(t) for t, _, _ in
                             sorted(TOKENS, key=lambda x: -len(x[0]))))

def mk_run(rpr, text, sub=False):
    rpr2 = rpr + ('<w:vertAlign w:val="subscript"/>' if sub else '')
    return f'<w:r><w:rPr>{rpr2}</w:rPr><w:t xml:space="preserve">{text}</w:t></w:r>'

def subscriptify(anchor, expected):
    """Split the run whose w:t contains `anchor`, converting TOKENS to base+subscript runs."""
    global xml
    i = xml.find(anchor)
    assert i != -1, f'anchor not found: {anchor!r}'
    assert xml.find(anchor, i + 1) == -1, f'anchor not unique: {anchor!r}'
    t_open = xml.rfind('<w:t', 0, i)
    t_openend = xml.find('>', t_open) + 1
    t_close = xml.find('</w:t>', i)
    text = xml[t_openend:t_close]
    r_open = xml.rfind('<w:r>', 0, t_open)
    r_close = xml.find('</w:r>', t_close) + len('</w:r>')
    run = xml[r_open:r_close]
    m = re.search(r'<w:rPr>(.*?)</w:rPr>', run, re.S)
    rpr = m.group(1).strip() if m else ''
    parts, pos, n = [], 0, 0
    for m2 in TOKPAT.finditer(text):
        pre = text[pos:m2.start()]
        base, sub = TOKMAP[m2.group(0)]
        if pre:
            parts.append(mk_run(rpr, pre))
        parts.append(mk_run(rpr, base))
        parts.append(mk_run(rpr, sub, sub=True))
        pos = m2.end()
        n += 1
    tail = text[pos:]
    if tail:
        parts.append(mk_run(rpr, tail))
    assert n == expected, f'[{anchor[:40]!r}] expected {expected} token(s), converted {n}'
    xml = xml[:r_open] + ''.join(parts) + xml[r_close:]
    log.append(f'F-08 subscripts: {n} token(s) in run anchored {anchor[:45]!r}')

SUBSCRIPT_RUNS = [
    ('У статті розглянуто задачу', 1),                    # UA abstract: R_max
    ('BOLA recasts rung selection', 1),                   # Q_t
    ('In (2), adopted from Spiteri', 1),                  # Q_t
    ('In (3), adopted from Yin', 2),                      # r_k x2
    ('is the raw value of feature', 3),                   # x_t,i  s_i  h_t
    ('is the bounded congestion-precursor value', 5),     # P_t Δcong_t τ_r τ_t collapse_t
    ('the maximum ladder bitrate', 1),                    # R_max
    ('is the bitrate selected for segment', 3),           # R_n x2, T_n
    ('is the actor probability of rung', 3),              # P_stall, P_t x2
    ('cRate is the recent-collapse indicator', 4),        # P_stall r_mid a*_prev b_max
    ('the subscripted ℒ terms', 2),                       # κ_t Â_t
    ('Per-scenario linear QoE (7)-(8)', 1),               # R_max (Table 2 title)
    ('statistically confirmed over the 80 paired', 1),    # R_max (stats para)
]
for anchor, exp in SUBSCRIPT_RUNS:
    subscriptify(anchor, exp)

# ============ FIX 2/5 (F-02 + F-05): table keepNext + repeated header rows ============
def find_table(title_marker):
    i = xml.find(title_marker)
    assert i != -1 and xml.find(title_marker, i + 1) == -1, title_marker
    tbl_start = xml.find('<w:tbl>', i)
    tbl_end = xml.find('</w:tbl>', tbl_start) + len('</w:tbl>')
    return i, tbl_start, tbl_end

def add_keepnext_to_ppr_after(pos_start, pos_end):
    """Insert <w:keepNext/> right after every <w:pPr> in xml[pos_start:pos_end]."""
    global xml
    seg = xml[pos_start:pos_end]
    n = seg.count('<w:pPr>')
    seg = seg.replace('<w:pPr>', '<w:pPr><w:keepNext/>')
    xml = xml[:pos_start] + seg + xml[pos_end:]
    return n

for tno in ('1', '2', '3', '4'):
    marker = f'>Table {tno} – </w:t>'
    ti, tbl_start, tbl_end = find_table(marker)
    # (a) keepNext on the title paragraph
    p_open = xml.rfind('<w:p>', 0, ti)
    ppr = xml.find('<w:pPr>', p_open)
    assert ppr != -1 and ppr < ti
    xml = xml[:ppr] + '<w:pPr><w:keepNext/>' + xml[ppr + len('<w:pPr>'):]
    # (b) header row: tblHeader + keepNext on its cell paragraphs
    ti, tbl_start, tbl_end = find_table(marker)  # refresh positions
    tr_start = xml.find('<w:tr>', tbl_start)
    tr_end = xml.find('</w:tr>', tr_start) + len('</w:tr>')
    assert '<w:trPr>' not in xml[tr_start:xml.find('<w:tc>', tr_start)]
    n_p = add_keepnext_to_ppr_after(tr_start, tr_end)
    xml = (xml[:tr_start] + '<w:tr><w:trPr><w:tblHeader/></w:trPr>'
           + xml[tr_start + len('<w:tr>'):])
    log.append(f'F-02/F-05 Table {tno}: title keepNext, header-row tblHeader, keepNext on {n_p} header paragraphs')

# ============ FIX 4 (F-03): footnote under Tables 2 and 3 ============
FOOTNOTE = ('<w:p><w:pPr><w:keepLines/><w:spacing w:before="40" w:after="120" w:line="240" w:lineRule="auto"/>'
            '<w:jc w:val="left"/></w:pPr><w:r><w:rPr>'
            '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>'
            '<w:b w:val="0"/><w:i/><w:sz w:val="16"/></w:rPr>'
            '<w:t>Note: percentages and per-scenario deltas are computed on unrounded per-seed means; '
            'recomputing them from the printed two-decimal values may therefore differ by a point or two.</w:t>'
            '</w:r></w:p>')
for tno in ('2', '3'):
    marker = f'>Table {tno} – </w:t>'
    ti, tbl_start, tbl_end = find_table(marker)
    xml = xml[:tbl_end] + FOOTNOTE + xml[tbl_end:]
    log.append(f'F-03 footnote inserted after Table {tno}')

open(PATH, 'w', encoding='utf-8').write(xml)
print(f'{len(log)} fix operations applied:')
for entry in log:
    print(' *', entry)
