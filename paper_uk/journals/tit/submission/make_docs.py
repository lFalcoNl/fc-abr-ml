#!/usr/bin/env python3
"""Supporting documents for the submission to «Телекомунікаційні та інформаційні технології» (ДУІКТ).

Writes, next to this script:
  suprovidnyi_lyst.docx          – cover letter (UA); the journal's AI policy asks for the AI declaration in it
  vidomosti_pro_avtora_ua.docx   – author information (UA), for the OJS "Contributors" step and the editor
  author_information_en.docx     – the same in English
  metadani_ojs.md                – title, abstract, keywords and both reference lists, ready to paste into OJS
The journal publishes no forms for these documents, so they are clean drafts; personal data stay as [ПОТРІБНІ ДАНІ].
Text of the article (title, abstracts, keywords, references, AI declaration) is taken from ../stattia_fcabr_tit.md.

Usage: python3 make_docs.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from build_tit import parse  # noqa: E402

D = parse((HERE.parent / "stattia_fcabr_tit.md").read_text(encoding="utf-8"))
AI_DECL = re.search(r"## Декларація про штучний інтелект\n\n(.*?)\n\n## ", D["BODY"], re.S).group(1).strip()
TITLE_UA = "Керування бітрейтом відео на зважених за ризиком квантильних сценаріях: попередньо зафіксована перевірка в браузері"
TITLE_EN = "Video bitrate control on risk-weighted quantile scenarios: a pre-specified evaluation in a browser"
N = "[ПОТРІБНІ ДАНІ: {}]"


def new_doc(lang: str) -> Document:
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(s, side, Cm(2))
    st = doc.styles["Normal"]
    st.font.name, st.font.size = "Times New Roman", Pt(12)
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    for a in ("ascii", "hAnsi", "cs", "eastAsia"):
        rf.set(qn("w:" + a), "Times New Roman")
    lg = rpr.find(qn("w:lang"))
    if lg is None:
        lg = rpr.makeelement(qn("w:lang"), {})
        rpr.append(lg)
    lg.set(qn("w:val"), lang)
    pf = st.paragraph_format
    pf.space_after, pf.line_spacing = Pt(4), 1.0
    cp = doc.core_properties
    cp.author = cp.last_modified_by = cp.comments = cp.keywords = cp.subject = cp.category = ""
    return doc


def para(doc, text="", bold=False, italic=False, align=None, size=None, indent=True):
    p = doc.add_paragraph()
    if align == "c":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "r":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if indent:
            p.paragraph_format.first_line_indent = Cm(1)
    r = p.add_run(text)
    r.bold, r.italic = bold, italic
    if size:
        r.font.size = Pt(size)
    return p


def table(doc, rows):
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    for k, v in rows:
        c = t.add_row().cells
        c[0].text, c[1].text = k, v
        c[0].width, c[1].width = Cm(6), Cm(11)
        for p in c[0].paragraphs:
            for r in p.runs:
                r.bold = True
    return t


def cover_letter():
    doc = new_doc("uk-UA")
    for line in ("Редакції журналу «Телекомунікаційні та інформаційні технології»",
                 "Державний університет інформаційно-комунікаційних технологій",
                 "вул. Солом'янська, 7, м. Київ, 03110, Україна", "tit@duikt.edu.ua"):
        para(doc, line, align="r").paragraph_format.space_after = Pt(0)
    para(doc, N.format("дата"), align="r")
    para(doc, "СУПРОВІДНИЙ ЛИСТ", bold=True, align="c")
    para(doc, "Шановна редакціє!", indent=False)
    para(doc, f"Прошу розглянути для публікації в журналі «Телекомунікаційні та інформаційні технології» статтю "
              f"«{TITLE_UA}». Автор – {N.format('прізвище, ім’я, по батькові')}, Національний університет "
              f"«Львівська політехніка». Мова статті – українська. Спеціальність – G5 (172) «Електронні комунікації та "
              f"радіотехніка»; стаття стосується також F3 (122), F6 (126) і F7 (123).")
    para(doc, "У статті запропоновано контролер FC-ABR для адаптивного керування бітрейтом відео в програвачі dash.js "
              "і перевірено його в підтверджувальному експерименті за критерієм, зафіксованим до отримання даних: 6000 "
              "вікон реальних мережевих трас Puffer, 30 000 сеансів у браузері через емулятор мережі. FC-ABR виграв у ThroughputRule, "
              "BOLA, RobustMPC і Fugu за всіма 10 первинними гіпотезами з поправкою Холма; QoE вища на 7,5–17,1 %, "
              "хоча б одну зупинку мають 13,7 % сеансів проти 29,3–46,3 %. Межі результату в статті викладено "
              "відкрито: запуск на 0,07 с повільніший, ніж у правил dash.js; за природної суміші мереж перевага над "
              "правилами dash.js становить лише 0,7–1,1 % QoE; результати отримано в емуляції з одним відеорядом, "
              "без глядачів.")
    para(doc, "Підтверджую, що:", indent=False)
    for item in (
        "стаття є оригінальною, раніше не публікувалася і не подана на розгляд до іншого видання;",
        "автор не входить до складу редакційної колегії журналу; конфлікту інтересів немає;",
        "автор ознайомився з вимогами до подання, політикою рецензування, політикою щодо допоміжних інструментів "
        "ШІ та положенням про авторські права і погоджується передати журналу право першої публікації на умовах "
        "ліцензії Creative Commons, визначеної журналом;",
        "для подвійного анонімного рецензування подано знеособлений файл статті (без даних автора у тексті та "
        "властивостях файлу); повний варіант з даними автора надам на вимогу редакції;",
        "протокол, код, журнали сеансів і скрипти аналізу доступні в публічному архіві (п. 5.3 статті);",
        "оплату публікації буде здійснено після схвалення статті редакцією.",
    ):
        p = para(doc, "– " + item, indent=False)
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.space_after = Pt(2)
    para(doc, "Декларація про використання штучного інтелекту (згідно з Політикою журналу щодо допоміжних "
              "інструментів ШІ):", bold=True, indent=False)
    para(doc, AI_DECL)
    para(doc, "Контактна особа для листування – автор: " + N.format("e-mail") + ", тел. " + N.format("телефон") + ".",
         indent=False)
    para(doc, "З повагою,", indent=False).paragraph_format.space_after = Pt(0)
    para(doc, N.format("ПІБ автора, науковий ступінь, посада") + "    ____________ (підпис)", indent=False)
    doc.save(HERE / "suprovidnyi_lyst.docx")


def author_ua():
    doc = new_doc("uk-UA")
    para(doc, "ВІДОМОСТІ ПРО АВТОРА", bold=True, align="c")
    para(doc, f"Стаття: «{TITLE_UA}»", indent=False)
    table(doc, [
        ("Прізвище, ім’я, по батькові (повністю)", "Макогон " + N.format("ім’я та по батькові")),
        ("Науковий ступінь", N.format("науковий ступінь або «без ступеня»")),
        ("Вчене звання", N.format("вчене звання або «без звання»")),
        ("Посада", N.format("посада")),
        ("Місце роботи (у називному відмінку)", "Національний університет «Львівська політехніка»"),
        ("Кафедра / підрозділ", N.format("назва кафедри")),
        ("Адреса установи", "вул. Степана Бандери, 12, м. Львів, 79013, Україна"),
        ("Місто, країна", "Львів, Україна"),
        ("ORCID ID", N.format("ORCID")),
        ("E-mail", N.format("e-mail")),
        ("Телефон", N.format("телефон")),
        ("Інші ідентифікатори (за наявності)", N.format("Scopus Author ID, Web of Science ResearcherID, Google Scholar")),
        ("Автор для листування", "так"),
        ("Чи входить до редакційної колегії журналу", "ні"),
        ("Спеціальність статті", "G5 (172) «Електронні комунікації та радіотехніка»; також F3 (122), F6 (126), F7 (123)"),
        ("Категорія оплати", "зовнішній автор (не працівник ДУІКТ) – 120 грн за сторінку"),
    ])
    doc.save(HERE / "vidomosti_pro_avtora_ua.docx")


def author_en():
    doc = new_doc("en-US")
    para(doc, "AUTHOR INFORMATION", bold=True, align="c")
    para(doc, f"Article: “{TITLE_EN}”", indent=False)
    table(doc, [
        ("Full name", N.format("Name Patronymic") + " Makohon"),
        ("Academic degree", N.format("academic degree or “none”")),
        ("Academic title", N.format("academic title or “none”")),
        ("Position", N.format("position")),
        ("Affiliation", "Lviv Polytechnic National University"),
        ("Department", N.format("department name in English")),
        ("Address", "12 Stepana Bandery St., Lviv, 79013, Ukraine"),
        ("City, country", "Lviv, Ukraine"),
        ("ORCID ID", N.format("ORCID")),
        ("E-mail", N.format("e-mail")),
        ("Phone", N.format("phone")),
        ("Other identifiers (if any)", N.format("Scopus Author ID, Web of Science ResearcherID, Google Scholar")),
        ("Corresponding author", "yes"),
        ("Member of the journal’s editorial board", "no"),
    ])
    doc.save(HERE / "author_information_en.docx")


def plain(s: str) -> str:
    return s.replace("*", "")


def metadata():
    refs_ua = [plain(r.strip()) for r in D["REFS_UA"].split("\n\n") if r.strip()]
    refs_en = [plain(r.strip()) for r in D["REFS_EN"].split("\n\n") if r.strip()]
    strip_no = lambda r: re.sub(r"^\d+\.\s+", "", r)
    kw = lambda s: "\n".join("- " + k for k in s.rstrip(".").split(", "))
    out = [
        "# Метадані для форми подання OJS (копіювати поля як є)",
        "",
        "Джерело – `../stattia_fcabr_tit.md`; перезібрати: `python3 make_docs.py`. Ключові слова вводити по одному "
        "(Enter після кожного). У полі «Список літератури» – по одному джерелу на рядок, без номерів.",
        "",
        "## Назва (укр.)", "", TITLE_UA, "",
        "## Title (EN)", "", TITLE_EN, "",
        "## Анотація (укр.)", "", plain(D["ABSTRACT"]), "",
        "## Abstract (EN)", "", plain(D["EN_ABSTRACT"]), "",
        "## Ключові слова (укр.)", "", kw(D["KEYWORDS"]), "",
        "## Keywords (EN)", "", kw(D["EN_KEYWORDS"]), "",
        "## Список літератури – поле «Список літератури» / References (латиницею, рекомендовано)", "",
        "\n".join(strip_no(r) for r in refs_en), "",
        "## Список використаної літератури мовою оригіналу (якщо форма просить і його)", "",
        "\n".join(strip_no(r) for r in refs_ua), "",
        "## Декларація про ШІ (для поля «Коментарі для редактора», разом із текстом супровідного листа)", "",
        AI_DECL, "",
    ]
    (HERE / "metadani_ojs.md").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    cover_letter()
    author_ua()
    author_en()
    metadata()
    print("wrote suprovidnyi_lyst.docx, vidomosti_pro_avtora_ua.docx, author_information_en.docx, metadani_ojs.md")
