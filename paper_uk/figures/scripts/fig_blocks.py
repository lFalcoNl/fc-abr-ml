#!/usr/bin/env python3
"""Block diagrams: Fig. 1 (system), Fig. 2 (R19n controller), Fig. 3 (research pipeline), Fig. 16 (data roles).
All labels in Ukrainian; greyscale only."""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from common import save


def box(ax, x, y, w, h, text, fc="0.95", ec="0.1", lw=0.9, hatch=None, fs=7, bold=False, ls="-"):
    p = FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06", fc=fc, ec=ec, lw=lw, hatch=hatch, ls=ls
    )
    ax.add_patch(p)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fs,
        fontweight="bold" if bold else "normal",
        wrap=True,
        bbox=dict(fc=fc, ec="none", pad=0.5) if hatch else None,
    )
    return (x, y, w, h)


def arrow(ax, p, q, style="-|>", ls="-", lw=1.0, text=None, toff=(0, 0.12), fs=7, color="0.1", rad=0.0):
    a = FancyArrowPatch(
        p, q, arrowstyle=style, mutation_scale=10, lw=lw, ls=ls, color=color, connectionstyle=f"arc3,rad={rad}"
    )
    ax.add_patch(a)
    if text:
        ax.text((p[0] + q[0]) / 2 + toff[0], (p[1] + q[1]) / 2 + toff[1], text, ha="center", va="center", fontsize=fs)


def canvas(w, h, xlim, ylim):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    return fig, ax


def fig1():
    fig, ax = canvas(8.4, 3.9, (0, 13), (0, 6))
    ax.add_patch(
        FancyBboxPatch((2.75, 0.45), 6.0, 4.85, boxstyle="round,pad=0.02", fc="none", ec="0.3", lw=0.9, ls="--")
    )
    ax.text(2.9, 5.15, "Емульований канал mahimahi (траса, затримка, черга)", fontsize=7.2, va="top")
    box(ax, 0.1, 2.3, 2.3, 1.5, "Мережева траса\nPuffer: пропускна\nздатність і RTT\nщосекунди", fc="0.88", fs=7)
    box(ax, 3.1, 3.0, 2.5, 1.6, "Браузер Chromium\n(Chrome for Testing\n141.0.7390.37)", fc="0.97", fs=7)
    box(ax, 3.1, 0.8, 2.5, 1.4, "Програвач\ndash.js 4.7.4\n(буфер, запити)", fc="0.9", fs=7)
    box(ax, 6.1, 0.8, 2.4, 1.4, "Власне правило\nABR (custom rule)", fc="0.8", fs=7, bold=True)
    box(ax, 9.9, 0.6, 3.0, 1.8, "Сервіс рішень R19n:\nпрогнозувальник +\nпланувальник MPC", fc="0.72", fs=7, bold=True)
    box(ax, 9.9, 3.1, 3.0, 1.8, "HTTP-сервер\nсегментів DASH\n(8 щаблів, 145–6000\nкбіт/с, сегменти 2 с)", fc="0.88", fs=7)
    arrow(ax, (2.4, 3.05), (2.75, 3.05))
    arrow(ax, (4.35, 3.0), (4.35, 2.2))
    arrow(ax, (5.6, 1.5), (6.1, 1.5))
    arrow(ax, (8.5, 1.75), (9.9, 1.75), text="/decide", toff=(0, 0.2))
    arrow(ax, (9.9, 1.2), (8.5, 1.2), text="щабель", toff=(0, -0.22))
    arrow(ax, (5.6, 4.3), (9.9, 4.3), text="запит сегмента k", toff=(0.6, 0.2))
    arrow(ax, (9.9, 3.5), (5.6, 3.5), text="дані сегмента", toff=(0.6, -0.22))
    arrow(ax, (4.35, 0.8), (11.4, 0.6), ls=":", lw=1.1, rad=0.18, color="0.35")
    ax.text(7.6, -0.45, "телеметрія: goodput, час завантаження, RTT, рівень буфера → контролер",
            fontsize=7, ha="center")
    save(fig, "fig01_architecture")


def fig2():
    fig, ax = canvas(8.6, 5.0, (0, 14), (0, 8.2))
    ax.text(0.1, 8.05, "Вхід: стан сеансу після завантаження сегмента k − 1", fontsize=7.2, va="top")
    box(ax, 0.1, 5.6, 2.9, 1.9, "Спостереження:\n8 останніх goodput,\nрозміри, RTT,\n7 статистик сеансу\n(28 ознак)", fc="0.92")
    box(ax, 3.4, 5.6, 3.7, 1.9, "Квантильний прогноз\nпропускної здатності:\nMLP 28–256–256–180,\n15 квантилів × 12 горизонтів\n(1…48 с), калібрування PIT", fc="0.8")
    box(ax, 7.5, 5.6, 3.0, 1.9, "Сценарії пропускної\nздатності P05, P20, P50\n(128 с, посекундно)", fc="0.88")
    box(ax, 10.9, 5.6, 3.0, 1.9, "Ваги сценаріїв\nтипово: 0,5 / 0,3 / 0,2\nрозгін: 0,2 / 0,3 / 0,5", fc="0.7")
    arrow(ax, (3.0, 6.55), (3.4, 6.55))
    arrow(ax, (7.1, 6.55), (7.5, 6.55))
    arrow(ax, (10.5, 6.55), (10.9, 6.55))
    box(ax, 2.6, 2.55, 7.6, 2.55,
        "Планувальник MPC з рухомим горизонтом\n"
        "• перший щабель + 6 сегментів, зміна щабля ≤ 2 за крок\n"
        "• модель програвача dash.js 4.7.4, реальні розміри сегментів\n"
        "• J = ΣVMAF − 40·(зупинка + запуск) − штраф перемикання (9,7/дБ SSIM)\n"
        "   − ціна байтів + цінність кінцевого буфера; сценарії зважуються\n"
        "• імовірнісне обмеження у штрафній формі: зупинка на песимістичному\n"
        "   сценарії P05 (вага 0,5) робить ризикований щабель невигідним",
        fc="0.94", fs=6.9)
    arrow(ax, (9.0, 5.6), (8.4, 5.1))
    arrow(ax, (12.4, 5.6), (10.2, 4.4), rad=-0.15)
    box(ax, 10.9, 2.75, 3.0, 2.1, "Вихід:\nщабель якості\nсегмента k", fc="0.6", bold=True, fs=7.5)
    arrow(ax, (10.2, 3.6), (10.9, 3.6))
    box(ax, 0.1, 0.2, 6.6, 1.95,
        "Модуль розгону (перевірка лише при k = 2, «тепле» з'єднання):\n"
        "goodput сегмента 1 > 1,5 × бітрейт верхнього щабля, АБО\n"
        "прогноз пропускної здатності > 3 × верхній щабель і goodput ≥ 6000 кбіт/с\n"
        "→ діє для 2 ≤ k ≤ 8, доки програвач на стартовому щаблі",
        fc="0.86", fs=6.3, ls=":")
    box(ax, 7.2, 0.2, 3.6, 1.95, "Дія розгону:\nваги 0,2 / 0,3 / 0,5;\nштраф першого\nперемикання × 0", fc="0.86", fs=6.9, ls=":")
    arrow(ax, (6.7, 1.15), (7.2, 1.15))
    arrow(ax, (9.0, 2.15), (8.0, 2.55))
    arrow(ax, (10.8, 1.3), (12.9, 5.6), ls=":", rad=0.2, color="0.3")
    save(fig, "fig02_controller")


def fig3():
    fig, ax = canvas(7.4, 3.8, (0, 12), (0, 6.2))
    steps_top = [
        ("Дані Puffer\n(публічні траси)", "0.92"),
        ("Навчання\nпрогнозувальника\n(2021-07…2022-01)", "0.92"),
        ("Розроблення:\nR19a…R19n на\nвікнах R18 (dev)", "0.85"),
        ("Попередня\nреєстрація +\nнезалежний огляд", "0.8"),
        ("Заморожування:\nманіфест\nхешів sha256", "0.7"),
    ]
    steps_bot = [
        ("Одноразовий\nжереб: 6000 вікон\n(сід 19, 10 міс.)", "0.7"),
        ("Сліпий прогін:\n60 браузерних\nвиконавців + симулятор", "0.8"),
        ("Сліпа перевірка\nповноти (лише\nлічильники)", "0.85"),
        ("Одноразове\nрозпечатування\n(захисний маркер)", "0.7"),
        ("Вердикт за\nзафіксованою\nпланкою", "0.55"),
    ]
    w, h = 2.05, 1.8
    xs = [0.1 + i * 2.38 for i in range(5)]
    for x, (t, fc) in zip(xs, steps_top):
        box(ax, x, 3.9, w, h, t, fc=fc, fs=6.5)
    for x, (t, fc) in zip(xs, steps_bot):
        box(ax, x, 0.5, w, h, t, fc=fc, fs=6.5)
    for i in range(4):
        arrow(ax, (xs[i] + w, 4.8), (xs[i + 1], 4.8))
        arrow(ax, (xs[i] + w, 1.4), (xs[i + 1], 1.4))
    ax.plot([xs[4] + w / 2, xs[4] + w / 2, xs[0] + w / 2], [3.9, 3.0, 3.0], color="0.1", lw=1.0)
    arrow(ax, (xs[0] + w / 2, 3.0), (xs[0] + w / 2, 2.3))
    ax.text(6.0, 3.3, "після заморожування жодне правило, розмір чи поріг не змінюється", ha="center", fontsize=7.3,
            style="italic")
    save(fig, "fig03_pipeline")


def fig16():
    fig, ax = canvas(7.4, 3.9, (0, 12), (0, 6.6))
    # time axis of Puffer months
    ax.annotate("", xy=(11.8, 0.5), xytext=(0.2, 0.5), arrowprops=dict(arrowstyle="-|>", lw=0.9))
    for x, t in [(0.4, "2021-07"), (2.3, "2022-01"), (4.1, "2022…2024"), (8.6, "2025-01"), (11.2, "2026-10")]:
        ax.text(x, 0.15, t, fontsize=7.3, ha="center")
    box(ax, 0.2, 4.6, 2.6, 1.6, "Навчання і\nкалібрування\nпрогнозувальника\n(перехресно за записами)", fc="0.85", fs=7.4)
    box(ax, 3.1, 4.6, 4.3, 1.6, "Розроблення: SEL/D300 (симулятор),\nвигорілі браузерні вікна,\nвікна жеребу R18 (4000) → dev R19", fc="0.7",
        fs=7.4)
    box(ax, 3.1, 2.3, 4.3, 1.8, "Закриті (запечатані) списки\nпопередніх раундів:\nне відкривалися,\nне читалися, не оцінювалися", fc="0.97",
        fs=7.4, hatch="////")
    box(ax, 7.9, 4.6, 3.9, 1.6, "Пул R19: 21 місяць 2025–2026\n(не читався до жеребу;\nлише 4 заголовки схеми)", fc="0.9", fs=7.4)
    box(ax, 7.9, 1.1, 3.9, 3.0, "Жереб R19 (сід 19, один раз):\n10 місяців × (300 повільних\n+ 300 нормальних) = 6000 вікон,\n5139 записів, 0 перетинів\nіз записами R18", fc="0.55",
        fs=6.6, bold=True)
    box(ax, 0.2, 1.1, 2.6, 2.6, "Ролі даних\nне змішуються:\nрозділення за\nмісяцями і\nзаписами", fc="0.95", fs=7.4)
    arrow(ax, (9.85, 4.6), (9.85, 4.1))
    ax.text(7.65, 3.2, "×", fontsize=16, ha="center", va="center")
    save(fig, "fig16_data_roles")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig16()
