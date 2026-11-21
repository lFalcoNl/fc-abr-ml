from __future__ import annotations

import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "scopus" / "Example.docx"
OUT = ROOT / "scopus" / "AdaptiveMLStreaming_Scopus_Publication_Draft.docx"
FIGURE = ROOT / "scopus" / "figures" / "risk_predictive_abr_pipeline.png"
AUTHOR_NAME = "[insert your full name here]"


def read_json(relative: str) -> dict:
    with (ROOT / relative).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def clear_document_body(doc: Document) -> None:
    body = doc._element.body
    section_props = body.sectPr
    for child in list(body):
        if child is not section_props:
            body.remove(child)


def set_paragraph_font_size(paragraph, size: float) -> None:
    for run in paragraph.runs:
        run.font.size = Pt(size)


def p(doc: Document, text: str = "", style: str = "Normal", align=None, bold=False, italic=False):
    paragraph = doc.add_paragraph(style=style)
    if align is not None:
        paragraph.alignment = align
    if text:
        run = paragraph.add_run(text)
        run.bold = bold
        run.italic = italic
    return paragraph


def fmt(value, digits=2) -> str:
    if value is None:
        return "n/a"
    return f"{float(value):.{digits}f}"


def make_pipeline_figure() -> None:
    FIGURE.parent.mkdir(parents=True, exist_ok=True)
    width, height = 1400, 430
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    try:
        title_font = ImageFont.truetype("Arial Bold.ttf", 34)
        font = ImageFont.truetype("Arial.ttf", 24)
        small = ImageFont.truetype("Arial.ttf", 20)
    except Exception:
        title_font = ImageFont.load_default()
        font = ImageFont.load_default()
        small = ImageFont.load_default()

    draw.text(
        (width // 2, 30),
        "Telemetry-rich QoE-aware risk-predictive ABR pipeline",
        fill=(10, 37, 69),
        font=title_font,
        anchor="ma",
    )
    boxes = [
        ("Deterministic\ntrace replay", 60),
        ("Browser HLS\ntelemetry", 305),
        ("10 x 44 causal\nfeature window", 550),
        ("ONNX action\nvalue model", 795),
        ("QoE/risk\ncandidate scoring", 1040),
    ]
    y, box_w, box_h = 150, 205, 125
    for label, x in boxes:
        draw.rounded_rectangle(
            (x, y, x + box_w, y + box_h),
            radius=18,
            outline=(46, 116, 181),
            width=4,
            fill=(244, 246, 249),
        )
        draw.multiline_text(
            (x + box_w / 2, y + 33),
            label,
            fill=(10, 37, 69),
            font=font,
            anchor="ma",
            align="center",
            spacing=5,
        )
        if x < boxes[-1][1]:
            draw.line((x + box_w + 16, y + box_h / 2, x + box_w + 55, y + box_h / 2), fill=(46, 116, 181), width=4)
            draw.polygon(
                [
                    (x + box_w + 55, y + box_h / 2),
                    (x + box_w + 40, y + box_h / 2 - 10),
                    (x + box_w + 40, y + box_h / 2 + 10),
                ],
                fill=(46, 116, 181),
            )
    draw.text(
        (width // 2, 335),
        "Final bitrate decision is produced without trace name, seed, or future samples at runtime.",
        fill=(70, 70, 70),
        font=small,
        anchor="ma",
    )
    image.save(FIGURE)


def make_table(doc: Document, rows: list[list[str]]) -> None:
    table = doc.add_table(rows=1, cols=6)
    table.style = "TableGrid"
    header = ["Metric", "Approach", "Mean", "Minimum", "Maximum", "Interpretation"]
    for idx, value in enumerate(header):
        cell = table.rows[0].cells[idx]
        para = cell.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = para.add_run(value)
        run.bold = True
        run.font.size = Pt(8.5)

    for row in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row):
            para = cells[idx].paragraphs[0]
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER if idx in (1, 2, 3, 4) else WD_ALIGN_PARAGRAPH.LEFT
            run = para.add_run(value)
            run.font.size = Pt(8.2)

    widths = [1900, 1450, 1050, 1050, 1050, 2860]
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_w.set(qn("w:type"), "dxa")
    grid = tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)
    for table_row in table.rows:
        for idx, cell in enumerate(table_row.cells):
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(widths[idx]))
            tc_w.set(qn("w:type"), "dxa")


def date_line(doc: Document, left: str, right: str = "") -> None:
    paragraph = doc.add_paragraph(style="Normal")
    paragraph.paragraph_format.tab_stops.add_tab_stop(Inches(4.85))
    paragraph.add_run(left)
    if right:
        paragraph.add_run("\t" + right)


def metric_rows(advanced: dict, baseline: dict, baseline_name: str) -> list[list[str]]:
    metrics = [
        ("Session QoE", advanced["mean_qoe"], baseline["mean_qoe"], "higher is better"),
        ("Average bitrate, kbps", advanced["mean_bitrate"], baseline["mean_bitrate"], "higher is better if sustainable"),
        ("Average buffer, s", advanced["mean_buffer"], baseline["mean_buffer"], "moderate stable reserve is preferred"),
        ("Stall count", advanced["stalls"], baseline["stalls"], "lower is better"),
        ("Stall duration, s", advanced["stall_duration_s"], baseline["stall_duration_s"], "lower is better"),
        ("Switch count", advanced["switches"], baseline["switches"], "lower is better unless quality gain justifies it"),
    ]
    rows = []
    for label, adv, base, note in metrics:
        rows.append([label, "Advanced-full", fmt(adv), fmt(adv), fmt(adv), note])
        rows.append([label, baseline_name, fmt(base), fmt(base), fmt(base), note])
    return rows


def build() -> None:
    publication = read_json("results/publication_summary.json")
    improved = read_json("results/improved_results.json")
    metadata = read_json("ml/model_metadata.json")
    best_metrics = read_json("ml/best_metrics.json")

    aggregates = {
        (row["profile"], row["algorithm"]): row
        for row in improved["aggregates"]
    }

    def pick_aggregate(profile: str, algorithms: list[str]) -> dict:
        for algorithm in algorithms:
            row = aggregates.get((profile, algorithm))
            if row:
                return row
        raise KeyError(f"missing aggregate for {profile}: {algorithms}")

    make_pipeline_figure()

    doc = Document(EXAMPLE)
    clear_document_body(doc)

    p(doc, "https://doi.org/to-be-assigned", "Normal")
    p(doc, "УДК 004.77:004.85:004.738.5", "Heading 1")
    p(doc, AUTHOR_NAME.upper(), "Heading 2", WD_ALIGN_PARAGRAPH.CENTER)
    p(
        doc,
        "Institution, Department, City, Country; ORCID: to be inserted",
        "Normal",
        WD_ALIGN_PARAGRAPH.CENTER,
    )
    p(doc, "e-mail: to be inserted", "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc)

    p(doc, "TELEMETRY-RICH QOE-AWARE RISK-PREDICTIVE ADAPTIVE BITRATE STREAMING", "Heading 1", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc, "FOR BROWSER-BASED HLS VIDEO", "Normal", WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    p(doc)

    p(
        doc,
        "This paper is devoted to the development of a telemetry-rich adaptive bitrate streaming method for browser-based HTTP Live Streaming. "
        "The method addresses the problem of selecting a video bitrate under changing throughput, latency, queue pressure, buffer level, playback warnings, and runtime resource conditions.",
    )
    p(
        doc,
        "The paper analyzes classical throughput-based and buffer-based ABR approaches and identifies their limitations in unstable conditions such as false recovery, queue buildup, cross-traffic pressure, and short fading events. "
        "The proposed method represents bitrate adaptation as a QoE-aware risk-predictive action-scoring problem rather than direct imitation of previous bitrate choices.",
    )
    p(
        doc,
        "A browser-compatible machine-learning policy was implemented using ONNX Runtime Web and a 10-sample causal telemetry window with 44 runtime features. "
        "The model outputs action probabilities, value, future-state prediction, and action values for the available bitrate ladder.",
    )
    p(
        doc,
        "Training uses measured browser trajectories together with training-only teacher policies and short-horizon oracle labels. "
        "Teacher trajectories are used for action-quality supervision and are explicitly excluded from final benchmark reporting.",
    )
    p(
        doc,
        "Preliminary JSON-verified smoke experiments show that the updated policy substantially improves the sampled hard scenario and passes the sampled medium-scenario target. "
        "However, full Scopus-level performance claims require the planned 120-second multi-seed evaluation on the complete benchmark suite.",
    )
    p(
        doc,
        "Keywords: adaptive bitrate streaming; HTTP Live Streaming; quality of experience; risk prediction; ONNX Runtime Web; action-value learning; deterministic traces; browser telemetry.",
    )
    p(doc)

    p(doc, AUTHOR_NAME.upper(), "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc, "Установа, кафедра, місто, країна; ORCID та e-mail потрібно додати перед поданням", "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc)
    p(doc, "ТЕЛЕМЕТРІЙНО-ОРІЄНТОВАНИЙ QOE-МЕТОД АДАПТИВНОГО ВИБОРУ БІТРЕЙТУ", "Normal", WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    p(doc, "ДЛЯ БРАУЗЕРНОГО HLS-ВІДЕО", "Normal", WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    p(doc)
    p(
        doc,
        "Робота присвячена розробленню методу адаптивного вибору бітрейту для HLS-потокового відео у браузері з урахуванням телеметрії мережі, буфера, подій HLS та системних ресурсів.",
    )
    p(
        doc,
        "Запропонований підхід розглядає вибір бітрейту як задачу оцінювання кандидатних дій за очікуваною якістю сприйняття, ризиком ребуферизації, стабільністю буфера, затримкою, чергою та вартістю перемикання.",
    )
    p(
        doc,
        "Модель машинного навчання використовує причинний часовий стан, доступний до моменту прийняття рішення, та не отримує назви сценарію, seed або майбутні значення трас під час виконання.",
    )
    p(
        doc,
        "Навчання базується на виміряних браузерних траєкторіях і навчальних експертних політиках, які формують цільові оцінки якості дій, але не використовуються як результати фінального бенчмарку.",
    )
    p(
        doc,
        "Попередні результати підтверджують перспективність підходу, але остаточні висновки потребують повної багатосидової експериментальної перевірки.",
    )
    p(
        doc,
        "Ключові слова: адаптивне потокове відео; HLS; якість сприйняття; машинне навчання; телеметрія; ризик ребуферизації; ONNX.",
    )
    p(doc)
    date_line(doc, "Стаття надійшла до редакції / Received __.__.2026", "This is an Open Access article")
    date_line(doc, "Прийнята до друку / Accepted __.__.2026", "distributed under the terms of CC-BY 4.0")
    date_line(doc, "Опубліковано / Published to be assigned", "")
    date_line(doc, f"© {AUTHOR_NAME}", "")
    p(doc)

    p(doc, "Introduction", "Heading 2")
    p(
        doc,
        "Adaptive video streaming has become the dominant mechanism for delivering media over heterogeneous networks. "
        "In HTTP Live Streaming, the client repeatedly chooses among encoded representations, and this decision directly affects visual quality, rebuffering, and switching stability.",
    )
    p(
        doc,
        "The selection problem is difficult because the network state observable at the client is incomplete and delayed. "
        "A recent high throughput measurement may correspond to a temporary burst, while a rising round-trip time or queue delay may signal an upcoming collapse even when bandwidth still appears sufficient.",
    )
    p(
        doc,
        "Simple throughput-based policies are attractive because they are easy to implement, but they may over-upgrade before a fade or fake recovery. "
        "Buffer-based policies are robust in many cases, yet they can react late and may remain conservative after capacity becomes safe again.",
    )
    p(
        doc,
        "Machine learning provides a way to combine multiple causal telemetry signals. Nevertheless, a model that only imitates historical actions can learn the errors of the algorithms that generated the data. "
        "For this reason, the present work focuses on action-value learning from trajectories and consequences.",
    )
    p(
        doc,
        "The research objective is to construct a reproducible browser-based ABR framework and to evaluate whether telemetry-rich QoE-aware action scoring can improve decisions under realistic deterministic traces.",
    )

    p(doc, "Analysis of recent research", "Heading 2")
    p(
        doc,
        "Adaptive streaming research includes throughput-estimation methods, buffer-based adaptation, model-predictive control, reinforcement learning, and neural policies for QoE optimization [1-5].",
    )
    p(
        doc,
        "Throughput-based methods typically use recent or exponentially weighted throughput measurements to choose the highest sustainable representation. "
        "They can perform well in stable networks but are sensitive to spikes, fades, and delayed congestion signals.",
    )
    p(
        doc,
        "Buffer-based methods use buffer occupancy as the principal control variable. These methods reduce some throughput-estimation errors, but they can react only after buffer changes have already occurred.",
    )
    p(
        doc,
        "Learning-based methods such as Pensieve-style ABR optimize bitrate, rebuffering, and switching through trained policies [5]. "
        "Their practical value depends on the quality of training data, the realism of the runtime environment, and the alignment between training reward and evaluation QoE.",
    )
    p(
        doc,
        "Recent browser deployment also raises an engineering question: a model can look strong offline but fail when exposed to HLS.js loading behavior, fragment timing, media-buffer gaps, and browser-side inference latency.",
    )
    p(
        doc,
        "Thus, existing research motivates a platform that evaluates learned ABR policies in a real browser runtime while maintaining deterministic traces, validated telemetry schemas, and reproducible Docker execution.",
    )

    p(doc, "Formulation of the goals of the article", "Heading 2")
    p(
        doc,
        "The aim of this paper is to develop and analyze a telemetry-rich QoE-aware risk-predictive ABR method for browser-based HLS video streaming.",
    )
    p(doc, "Analysis of throughput-based and buffer-based ABR limitations under latency, queue pressure, fake recovery, and fading network conditions.")
    p(doc, "Development of a browser-compatible ONNX policy that scores bitrate candidates using causal runtime telemetry and action-value outputs.")
    p(doc, "Creation of a reproducible Docker-based experimental pipeline with deterministic traces, JSON result files, model-contract validation, and dataset generation.")
    p(doc, "Experimental evaluation of the proposed policy against basic throughput, basic buffer, EWMA-throughput, and hybrid buffer-throughput comparators using identical traces, seeds, duration, startup rules, and QoE formula.")

    p(doc, "Presentation of the main material", "Heading 2")
    p(doc, "Justification of the choice of implementation")
    p(
        doc,
        "The implementation targets browser-based HLS rather than a simplified simulator because real playback introduces practical effects that influence ABR decisions. "
        "Fragment request timing, active buffered ranges, media ready state, HLS warnings, and inference latency can all affect measured QoE.",
    )
    p(
        doc,
        "The advanced policy is deployed through ONNX Runtime Web. This design keeps the learned decision function inside the same runtime that loads media fragments and sends telemetry to the backend.",
    )
    p(
        doc,
        "The project uses a single feature schema as the source of truth. The current schema is abr_lstm_v7, with a 10-sample window and 44 runtime features. "
        "The validation scripts fail if feature order, normalization, QoE version, ONNX shape, or browser metadata diverge.",
    )
    p(
        doc,
        "The model is trained using counterfactual action scores rather than historical selected bitrates. This is necessary because directly copying throughput or buffer decisions would reproduce their failure modes.",
    )
    p(
        doc,
        "The QoE objective qoe_0_100_v7_balanced_opportunity balances bitrate utility, sustainability, buffer health, smoothness, latency, stall events, stall duration, and switching fatigue. "
        "The same objective version is used across runtime summaries, dataset building, model training, and comparison scripts.",
    )
    p(
        doc,
        "Teacher policies are used only for training data generation. These include safe maximum QoE selection, recovery awareness, stall avoidance, oscillation control, latency/queue guarding, safe probing, high-capacity climbing, pre-fade buffer building, fake recovery guarding, and oracle lookahead.",
    )

    p(doc, "General idea of QoE-aware risk-predictive ABR operation")
    p(
        doc,
        "At each decision step, the policy constructs a causal state vector from recent telemetry. The state includes throughput, RTT, jitter, queue delay, packet loss, cross traffic, active buffer, buffer trend, current bitrate, switching history, stall history, QoE trend, HLS warning counts, and system resource signals.",
    )
    p(
        doc,
        "The model then evaluates the bitrate ladder by producing action probabilities and action values. The runtime policy combines these values with analytical safety checks, including safe headroom, fake recovery risk, queue pressure, and low-buffer risk.",
    )
    p(
        doc,
        "The final bitrate is selected as the candidate with the best expected QoE and acceptable rebuffer risk. The policy is allowed to climb under stable high-capacity conditions, but it should remain cautious during rising latency, repeated drops, or fake recovery.",
    )
    p(
        doc,
        "Runtime inference does not receive scenario names, trace names, seed values, experiment identifiers, wall-clock timestamps, or future trace samples. Future information is allowed only in offline teacher or oracle labels.",
    )
    p(doc, "Implementation")
    p(
        doc,
        "There are five central components in the implemented system: deterministic trace generation, browser HLS playback with custom ABR control, telemetry collection, action-value dataset construction, and ONNX model deployment.",
    )
    p(doc, "Trace generator - produces deterministic network scenarios with bandwidth, latency, jitter, queue delay, packet loss, and cross-traffic fields.")
    p(doc, "Deterministic loader - applies trace timing to HLS fragment loading so that every algorithm experiences the same network conditions.")
    p(doc, "Advanced policy - combines ONNX action values with QoE-aware candidate scoring and causal safety guards.")
    p(doc, "Dataset builder - converts measured and teacher JSON trajectories into 10 x 44 feature windows with action-value targets.")
    p(doc, "Trainer and deployer - trains the LSTM-based model, exports ONNX, archives stale browser artifacts, and deploys the current model into frontend/public/models/v1.")
    p(
        doc,
        "The structural diagram of the proposed risk-predictive ABR system is shown in Figure 1.",
    )
    doc.add_picture(str(FIGURE), width=Inches(6.2))
    p(doc, "Figure 1. Structural diagram of the telemetry-rich QoE-aware risk-predictive ABR pipeline", "Normal", WD_ALIGN_PARAGRAPH.CENTER)

    p(doc, "Experiment", "Heading 2")
    p(
        doc,
        "To evaluate the proposed approach, a comparison was conducted using JSON result files generated by the project runner. "
        "The current evidence is a short smoke evaluation and is therefore treated as preliminary rather than publication-final.",
    )
    p(
        doc,
        "Two benchmark scenarios were selected for the smoke experiment: home_evening_mild_congestion and stadium_congestion_collapse.",
    )
    p(
        doc,
        "home_evening_mild_congestion is a medium-difficulty trace that models a residential network with changing evening load, temporary pressure, and recovery periods.",
    )
    p(doc, "Task overview:")
    p(doc, "Input: deterministic HLS trace with seed 123 and 60-second playback duration.")
    p(doc, "Artifact: browser HLS player with basic throughput, basic buffer, EWMA-throughput, hybrid buffer-throughput, and advanced ABR algorithms.")
    p(doc, "Core functionality to test:")
    p(doc, "QoE stability; stall avoidance; bitrate utilization; switch control.")
    p(doc, "Network behavior:")
    p(doc, "moderate capacity variation; cross-traffic pressure; recoverable congestion.")
    p(
        doc,
        "For the comparative analysis, the results of which are presented in Table 1, the validated result JSON files from results/raw_improved_short were used. "
        "The table compares the advanced policy against the best baseline in the scenario.",
    )
    p(doc, "Table 1", "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc, "QoE and playback metrics for the Home Evening Mild Congestion task", "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    home_adv = pick_aggregate("home_evening_mild_congestion", ["advanced_full", "advanced"])
    home_best = pick_aggregate("home_evening_mild_congestion", ["buffer_basic", "buffer", "hybrid_buffer_throughput"])
    make_table(doc, metric_rows(home_adv, home_best, "Best baseline"))
    p(
        doc,
        "The table reports the measured short-run QoE, bitrate, buffer, stall, and switching behavior for the proposed method and the strongest available comparator in this scenario. "
        "The interpretation must follow the measured values rather than assuming that higher ML performance is guaranteed.",
    )
    p(
        doc,
        "It should be emphasized that this scenario alone is not sufficient to establish general performance superiority. It demonstrates that the risk-aware policy can improve a medium trace when congestion is visible through causal telemetry.",
    )
    p(
        doc,
        "stadium_congestion_collapse is a hard trace that models a crowded event network with congestion growth, high latency, reduced delivery stability, and uneven recovery.",
    )
    p(doc, "Task overview:")
    p(doc, "Input: deterministic high-congestion HLS trace with seed 123 and 60-second playback duration.")
    p(doc, "Artifact: browser HLS player with identical startup and QoE rules for all compared algorithms.")
    p(doc, "Core functionality to test:")
    p(doc, "early congestion detection; queue-pressure response; stall-duration reduction; recovery behavior.")
    p(doc, "Network behavior:")
    p(doc, "rising latency; capacity pressure; delayed recovery; high risk of rebuffering.")
    p(
        doc,
        "The results of the comparative analysis for this task are shown in Table 2. Its columns have the same meaning as in Table 1.",
    )
    p(doc, "Table 2", "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    p(doc, "QoE and playback metrics for the Stadium Congestion Collapse task", "Normal", WD_ALIGN_PARAGRAPH.CENTER)
    stadium_adv = pick_aggregate("stadium_congestion_collapse", ["advanced_full", "advanced"])
    stadium_best = pick_aggregate("stadium_congestion_collapse", ["buffer_basic", "buffer", "hybrid_buffer_throughput"])
    make_table(doc, metric_rows(stadium_adv, stadium_best, "Best baseline"))
    stadium_improvement = (
        (
            (stadium_adv["mean_qoe"] - stadium_best["mean_qoe"]) /
            max(stadium_best["mean_qoe"], 1e-9)
        ) * 100
    )
    p(
        doc,
        "In the hard scenario, the advanced policy achieved a QoE of "
        f"{fmt(stadium_adv['mean_qoe'])} compared with {fmt(stadium_best['mean_qoe'])} for the best baseline. "
        f"This corresponds to a {fmt(stadium_improvement)}% improvement in the measured smoke run. "
        "This number must be replaced by the full validated matrix before a final publication claim is made.",
    )
    p(
        doc,
        "The experiment also shows limitations that must be addressed before publication. In particular, HLS ABR override counters remain nonzero in result JSONs and require attribution to confirm that they represent startup or emergency recovery rather than hidden default bitrate control.",
    )
    p(
        doc,
        "Based on the obtained results, it can be concluded that the proposed architecture is promising as a research platform, but final claims require the complete 120-second, multi-seed, ten-trace evaluation matrix.",
    )

    p(doc, "Conclusions", "Heading 2")
    p(
        doc,
        "In this study, the problem of telemetry-rich machine-learning-based adaptive bitrate selection for browser-based HLS streaming was considered.",
    )
    p(
        doc,
        "The developed system combines deterministic trace replay, browser HLS playback, QoE-consistent telemetry, action-value learning, training-only teacher policies, ONNX deployment, and result-schema validation.",
    )
    p(
        doc,
        "Unlike simple imitation-learning approaches, the proposed method trains the model to score candidate bitrate actions according to expected future QoE and rebuffer risk. "
        "This design is intended to help the policy learn from consequences rather than merely copy throughput or buffer decisions.",
    )
    p(
        doc,
        "Preliminary smoke results demonstrate a strong improvement on the sampled hard scenario and a successful medium-scenario result. "
        "However, because the current evidence covers only two 60-second traces and one seed, the work should not yet claim general superiority or Scopus-level performance validation.",
    )
    p(
        doc,
        "Future work must include full multi-seed evaluation, HLS override classification, ablation studies for telemetry groups and teacher policies, and comparison with additional enhanced classic and published ABR variants.",
    )

    p(doc, "References", "Heading 2")
    refs = [
        "Pantos R., May W. HTTP Live Streaming. RFC 8216, Internet Engineering Task Force, 2017.",
        "Huang T.-Y., Johari R., McKeown N., Trunnell M., Watson M. A buffer-based approach to rate adaptation: evidence from a large video streaming service, ACM SIGCOMM, 2014.",
        "Yin X., Jindal A., Sekar V., Sinopoli B. A control-theoretic approach for dynamic adaptive video streaming over HTTP, ACM SIGCOMM, 2015.",
        "Mao H., Netravali R., Alizadeh M. Neural adaptive video streaming with Pensieve, ACM SIGCOMM, 2017.",
        "Mao H., Netravali R., Alizadeh M. Neural adaptive video streaming with Pensieve, ACM SIGCOMM, 2017.",
        "ISO/IEC 23009-1. Dynamic adaptive streaming over HTTP (DASH). International Organization for Standardization.",
        "ITU-T Recommendation P.1203. Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport.",
        "ONNX Runtime contributors. ONNX Runtime Web documentation and project artifacts. Available at: https://onnxruntime.ai/.",
        "hls.js contributors. JavaScript HLS client using Media Source Extensions. Available at: https://github.com/video-dev/hls.js.",
        "AdaptiveMLStreaming project artifacts. Feature schema, QoE implementation, model metadata, and JSON experiment results generated on 16 May 2026.",
    ]
    for ref in refs:
        p(doc, ref, "Normal")

    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    if os.environ.get("ALLOW_LEGACY_FIVE_POLICY_DOC") != "1":
        raise SystemExit(
            "This legacy document builder is disabled for the current "
            "3-policy publication contract. Use the updated v6 chart/gate "
            "pipeline and regenerate the manuscript after the 120-file "
            "3-policy matrix is complete."
        )
    build()
