"""Block diagrams of the revised article (greyscale, 300 dpi): test bench, controller, test protocol."""
from __future__ import annotations

from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from common import plt, save


def box(ax, x, y, w, h, text, fill="white", bold=False, fs=9, dashed=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fill, ec="0.1", lw=1.1, ls="--" if dashed else "-"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal", linespacing=1.25)


def arrow(ax, p, q, text=None, dy=0.12, both=False, fs=7.8, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="<|-|>" if both else "-|>", mutation_scale=12, lw=1.1, color="0.1", connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2))
    if text:
        ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + dy, text, ha="center", va="center", fontsize=fs, color="0.15", bbox=dict(fc="white", ec="none", pad=0.6))


def canvas(w, h, figsize):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def fig1_bench():
    fig, ax = canvas(12, 6.6, (10.4, 5.72))
    ax.text(0.1, 6.35, "а) браузерне середовище", fontsize=9.5, fontweight="bold")
    box(ax, 0.1, 4.3, 2.0, 1.5, "Вікно траси\nPuffer:\nшвидкість і RTT\nщосекунди", fill="0.92")
    box(ax, 2.9, 4.3, 2.0, 1.5, "Емулятор мережі\nmahimahi", )
    box(ax, 5.7, 3.9, 3.3, 2.3, "", fill="0.96")
    ax.text(7.35, 5.95, "Браузер Chromium", ha="center", fontsize=9, fontweight="bold")
    box(ax, 5.9, 4.9, 2.9, 0.75, "програвач dash.js 4.7.4")
    box(ax, 5.9, 4.05, 2.9, 0.7, "правило ABR", fill="0.85", bold=True)
    box(ax, 9.9, 4.85, 2.0, 1.25, "Сервіс рішень:\nFC-ABR, RobustMPC,\nFugu", fill="0.85")
    box(ax, 9.9, 3.5, 2.0, 0.9, "Журнал сеансу\n(без показників)")
    box(ax, 2.9, 2.75, 2.0, 0.9, "HTTP-сервер\nіз сегментами відео")
    arrow(ax, (2.1, 5.05), (2.9, 5.05))
    arrow(ax, (4.9, 5.05), (5.7, 5.05))
    arrow(ax, (3.9, 3.65), (3.9, 4.3))
    arrow(ax, (8.8, 4.55), (9.9, 5.3), both=True)
    ax.text(9.35, 4.6, "запит,\nрішення", ha="center", va="top", fontsize=7.5, color="0.15")
    arrow(ax, (8.8, 4.25), (9.9, 3.95))
    ax.plot([0.1, 11.9], [2.35, 2.35], color="0.5", lw=0.8, ls=(0, (4, 3)))
    ax.text(0.1, 2.05, "б) трасовий симулятор (ті самі вікна, ті самі алгоритми)", fontsize=9.5, fontweight="bold")
    box(ax, 0.1, 0.35, 2.0, 1.3, "Те саме\nвікно траси", fill="0.92")
    box(ax, 2.9, 0.35, 3.0, 1.3, "Модель мережі\nі програвача dash.js")
    box(ax, 6.7, 0.35, 2.3, 1.3, "Той самий код\nп'яти алгоритмів", fill="0.85")
    box(ax, 9.9, 0.35, 2.0, 1.3, "Єдиний скрипт\nпоказників\nі статистики", fill="0.92", bold=True)
    arrow(ax, (2.1, 1.0), (2.9, 1.0))
    arrow(ax, (5.9, 1.0), (6.7, 1.0), both=True)
    arrow(ax, (9.0, 1.0), (9.9, 1.0))
    arrow(ax, (10.9, 3.5), (10.9, 1.65))
    save(fig, "fig01_architecture")


def fig_controller():
    fig, ax = canvas(12, 4.6, (10.4, 3.99))
    box(ax, 0.1, 1.7, 1.9, 1.4, "Історія сеансу:\n8 завантажень,\nRTT, буфер", fill="0.92")
    box(ax, 2.6, 1.7, 2.0, 1.4, "Квантильний\nпрогноз\nпропускної\nздатності")
    box(ax, 5.2, 3.2, 1.9, 0.9, "сценарій P05\nвага 0,5", fs=8.5)
    box(ax, 5.2, 1.95, 1.9, 0.9, "сценарій P20\nвага 0,3", fs=8.5)
    box(ax, 5.2, 0.7, 1.9, 0.9, "сценарій P50\nвага 0,2", fs=8.5)
    box(ax, 7.8, 1.3, 2.2, 2.2, "Планувальник:\nмодель dash.js\nна кожному\nсценарії,\nна 7 сегментів", fill="0.85", bold=True, fs=8.8)
    box(ax, 10.5, 1.7, 1.4, 1.4, "Рішення:\nщабель і\nfastSwitch", fill="0.92", fs=8.8)
    box(ax, 7.8, 0.05, 2.2, 0.85, "Правило розгону\n(лише на старті)", dashed=True, fs=8.5)
    arrow(ax, (2.0, 2.4), (2.6, 2.4))
    for y in (3.65, 2.4, 1.15):
        arrow(ax, (4.6, 2.4), (5.2, y))
        arrow(ax, (7.1, y), (7.8, 2.4))
    arrow(ax, (10.0, 2.4), (10.5, 2.4))
    arrow(ax, (8.9, 0.9), (8.9, 1.3))
    ax.text(10.1, 0.48, "змінює ваги\nсценаріїв", ha="left", va="center", fontsize=8)
    ax.text(6.15, 4.4, "три сценарії пропускної здатності", ha="center", fontsize=8.5, style="italic")
    save(fig, "fig02_controller")


def fig_protocol():
    fig, ax = canvas(12, 5.0, (10.4, 4.33))
    steps = [("1. Розробка", "дані 2022–2024 рр.;\nвибір варіанта FC-ABR", "0.92"), ("2. Заморожування", "код, критерій і правила\nзбоїв зафіксовано\nманіфестом хешів", "0.85"), ("3. Жереб", "6000 нових вікон\n2025–2026 рр.,\nодин раз", "white"), ("4. Прогін наосліп", "браузер:\n30 000 сеансів;\nсимулятор: ті самі вікна", "white")]
    x = 0.1
    for k, (t, d, f) in enumerate(steps):
        box(ax, x, 3.0, 2.6, 1.7, "", fill=f)
        ax.text(x + 1.3, 4.35, t, ha="center", fontsize=9.2, fontweight="bold")
        ax.text(x + 1.3, 3.6, d, ha="center", va="center", fontsize=8.2, linespacing=1.25)
        if k < 3:
            arrow(ax, (x + 2.62, 3.85), (x + 3.05, 3.85))
        x += 3.07
    steps2 = [("8. Незалежний\nперерахунок", "власний код із сирих\nжурналів: збіг", "0.92"), ("7. Вердикт", "10 гіпотез переваги\nі 12 перевірок\n«не гірше»", "0.85"), ("6. Розпечатування", "показники обчислено\nодин раз", "white"), ("5. Перевірка\nповноти", "лише лічильники;\nповтор вікон без журналу", "white")]
    x = 0.1
    for k, (t, d, f) in enumerate(steps2):
        box(ax, x, 0.3, 2.6, 1.7, "", fill=f)
        ax.text(x + 1.3, 1.55 if "\n" in t else 1.65, t, ha="center", va="center", fontsize=9.2, fontweight="bold", linespacing=1.1)
        ax.text(x + 1.3, 0.75, d, ha="center", va="center", fontsize=8.2, linespacing=1.25)
        if k < 3:
            arrow(ax, (x + 3.07, 1.15), (x + 2.6, 1.15))
        x += 3.07
    arrow(ax, (10.61, 3.0), (10.61, 2.0))
    ax.plot([3.1, 11.9], [2.72, 2.72], color="0.3", lw=1.0, ls=(0, (4, 3)))
    ax.text(3.2, 2.42, "кроки 2–8: правила, обсяг і пороги вже не змінюються", fontsize=8, style="italic", color="0.2")
    save(fig, "fig03_protocol")


if __name__ == "__main__":
    fig1_bench()
    fig_controller()
    fig_protocol()
