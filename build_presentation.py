"""Generate OS_Final_Project_Topic2_Presentation.pptx (16:9 widescreen deck).

All embedded PNG figures are scaled proportionally from their pixel dimensions
via Pillow so zero images are stretched or distorted. Speaker notes are attached
to every slide.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
OUT_PATH = ROOT / "OS_Final_Project_Topic2_Presentation.pptx"

FONT_NAME = "Microsoft JhengHei"
MONO_FONT = "Consolas"

# Color palette matching the website & matplotlib figures
BG_LIGHT = RGBColor(248, 250, 252)
WHITE = RGBColor(255, 255, 255)
INK = RGBColor(15, 23, 42)
MUTED = RGBColor(71, 85, 105)
SUBTLE = RGBColor(100, 116, 139)
BORDER = RGBColor(226, 232, 240)
CPU_BLUE = RGBColor(37, 99, 235)
CPU_SOFT = RGBColor(219, 234, 254)
MEM_ORANGE = RGBColor(234, 88, 12)
MEM_SOFT = RGBColor(255, 237, 213)
DANGER_RED = RGBColor(220, 38, 38)
TEAL = RGBColor(13, 148, 136)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def set_slide_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, kicker: str, title: str, page_num: int, total_pages: int = 11) -> None:
    # Top subtle accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = CPU_BLUE
    bar.line.fill.background()

    # Kicker
    k_box = slide.shapes.add_textbox(Inches(0.65), Inches(0.22), Inches(10.0), Inches(0.3))
    tf_k = k_box.text_frame
    tf_k.word_wrap = True
    tf_k.margin_left = tf_k.margin_top = tf_k.margin_right = tf_k.margin_bottom = 0
    p_k = tf_k.paragraphs[0]
    p_k.text = kicker.upper()
    p_k.font.name = FONT_NAME
    p_k.font.size = Pt(10.5)
    p_k.font.bold = True
    p_k.font.color.rgb = CPU_BLUE

    # Title
    t_box = slide.shapes.add_textbox(Inches(0.65), Inches(0.48), Inches(12.0), Inches(0.55))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.name = FONT_NAME
    p_t.font.size = Pt(22)
    p_t.font.bold = True
    p_t.font.color.rgb = INK

    # Divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.08), Inches(12.03), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER
    line.line.fill.background()

    # Footer
    f_box = slide.shapes.add_textbox(Inches(0.65), Inches(7.05), Inches(9.5), Inches(0.3))
    tf_f = f_box.text_frame
    tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
    p_f = tf_f.paragraphs[0]
    p_f.text = "os-2026-alibaba-trace · Operating Systems Final Project (Topic 2)"
    p_f.font.name = FONT_NAME
    p_f.font.size = Pt(10)
    p_f.font.color.rgb = SUBTLE

    p_box = slide.shapes.add_textbox(Inches(11.3), Inches(7.05), Inches(1.38), Inches(0.3))
    tf_p = p_box.text_frame
    tf_p.margin_left = tf_p.margin_top = tf_p.margin_right = tf_p.margin_bottom = 0
    p_num = tf_p.paragraphs[0]
    p_num.alignment = PP_ALIGN.RIGHT
    p_num.text = f"{page_num} / {total_pages}"
    p_num.font.name = FONT_NAME
    p_num.font.size = Pt(10)
    p_num.font.bold = True
    p_num.font.color.rgb = SUBTLE


def add_card(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    title: str = "",
    bullets: list[str] | None = None,
    accent: RGBColor = CPU_BLUE,
    fill_color: RGBColor = WHITE,
    font_size: float = 13.0,
) -> None:
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height),
    )
    shape.adjustments[0] = 0.03
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = BORDER
    shape.line.width = Pt(1.0)

    # Top inner padding text frame
    tb = slide.shapes.add_textbox(
        Inches(left + 0.2),
        Inches(top + 0.16),
        Inches(width - 0.4),
        Inches(height - 0.32),
    )
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    first = True
    if title:
        p = tf.paragraphs[0]
        first = False
        p.text = title
        p.font.name = FONT_NAME
        p.font.size = Pt(14.5)
        p.font.bold = True
        p.font.color.rgb = accent
        p.space_after = Pt(8)

    if bullets:
        for item in bullets:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = f"• {item}"
            p.font.name = FONT_NAME
            p.font.size = Pt(font_size)
            p.font.color.rgb = MUTED
            p.space_after = Pt(6)
            p.line_spacing = 1.22


def add_kpi_card(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    value: str,
    label: str,
    color: RGBColor,
) -> None:
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height),
    )
    shape.adjustments[0] = 0.06
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BORDER
    shape.line.width = Pt(1.0)

    tb = slide.shapes.add_textbox(
        Inches(left + 0.18),
        Inches(top + 0.16),
        Inches(width - 0.36),
        Inches(height - 0.28),
    )
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p_val = tf.paragraphs[0]
    p_val.text = value
    p_val.font.name = FONT_NAME
    p_val.font.size = Pt(24)
    p_val.font.bold = True
    p_val.font.color.rgb = color
    p_val.space_after = Pt(4)

    p_lbl = tf.add_paragraph()
    p_lbl.text = label
    p_lbl.font.name = FONT_NAME
    p_lbl.font.size = Pt(11.5)
    p_lbl.font.color.rgb = MUTED


def add_picture_fit(
    slide,
    img_name: str,
    left: float,
    top: float,
    max_w: float,
    max_h: float,
    with_border: bool = True,
) -> None:
    img_path = ROOT / img_name
    with Image.open(img_path) as im:
        w_px, h_px = im.size

    aspect = w_px / h_px
    box_aspect = max_w / max_h
    if aspect >= box_aspect:
        draw_w = max_w
        draw_h = max_w / aspect
    else:
        draw_h = max_h
        draw_w = max_h * aspect

    x = left + (max_w - draw_w) / 2
    y = top + (max_h - draw_h) / 2

    if with_border:
        frame = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(left),
            Inches(top),
            Inches(max_w),
            Inches(max_h),
        )
        frame.adjustments[0] = 0.02
        frame.fill.solid()
        frame.fill.fore_color.rgb = WHITE
        frame.line.color.rgb = BORDER
        frame.line.width = Pt(1.0)
        # Re-fit with small padding
        pad = 0.12
        avail_w = max_w - 2 * pad
        avail_h = max_h - 2 * pad
        if aspect >= (avail_w / avail_h):
            draw_w = avail_w
            draw_h = avail_w / aspect
        else:
            draw_h = avail_h
            draw_w = avail_h * aspect
        x = left + (max_w - draw_w) / 2
        y = top + (max_h - draw_h) / 2

    slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(draw_w), height=Inches(draw_h))


def set_notes(slide, text: str) -> None:
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text


def build() -> None:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank_layout = prs.slide_layouts[6]

    # ------------------------------------------------------------------
    # Slide 1: Cover
    # ------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1, BG_LIGHT)
    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.14))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = CPU_BLUE
    top_bar.line.fill.background()

    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(0.75), Inches(4.5), Inches(0.42))
    badge.adjustments[0] = 0.5
    badge.fill.solid()
    badge.fill.fore_color.rgb = CPU_SOFT
    badge.line.fill.background()
    tf_b = badge.text_frame
    tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
    p_b = tf_b.paragraphs[0]
    p_b.alignment = PP_ALIGN.CENTER
    p_b.text = "作業系統期末專題 · Topic 2"
    p_b.font.name = FONT_NAME
    p_b.font.size = Pt(12.5)
    p_b.font.bold = True
    p_b.font.color.rgb = CPU_BLUE

    title_box = s1.shapes.add_textbox(Inches(0.75), Inches(1.42), Inches(11.8), Inches(1.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "真實運算系統中的 CPU 與記憶體資源分析"
    p1.font.name = FONT_NAME
    p1.font.size = Pt(34)
    p1.font.bold = True
    p1.font.color.rgb = INK
    p1.space_after = Pt(8)

    p2 = tf.add_paragraph()
    p2.text = "CPU and Memory Resource Analysis in Real Computing Systems"
    p2.font.name = FONT_NAME
    p2.font.size = Pt(19)
    p2.font.bold = True
    p2.font.color.rgb = MUTED

    sub_box = s1.shapes.add_textbox(Inches(0.75), Inches(3.25), Inches(11.6), Inches(0.95))
    tf_sub = sub_box.text_frame
    tf_sub.word_wrap = True
    ps = tf_sub.paragraphs[0]
    ps.text = (
        "基於 Alibaba Cluster Trace 2017（1,310 台機器、11.9 小時共 187,962 筆有效紀錄），"
        "從「單機 OS 核心行為」與「叢集排程器決策」雙重視角解析負載波動、資源錯配與離峰黏著性。"
    )
    ps.font.name = FONT_NAME
    ps.font.size = Pt(14.5)
    ps.font.color.rgb = MUTED
    ps.line_spacing = 1.3

    kpis = [
        ("187,962", "有效 5 分鐘取樣紀錄", CPU_BLUE),
        ("1,310 台", "使用中機器（全為 64 核心）", MEM_ORANGE),
        ("0 / 1,310", "平均 CPU > 記憶體機器數", DANGER_RED),
        ("0.16%", "突破 load1 > 64 核心門檻", TEAL),
    ]
    for i, (val, lbl, col) in enumerate(kpis):
        add_kpi_card(s1, 0.75 + i * 3.0, 4.65, 2.82, 1.38, val, lbl, col)

    foot1 = s1.shapes.add_textbox(Inches(0.75), Inches(6.72), Inches(11.8), Inches(0.35))
    p_f1 = foot1.text_frame.paragraphs[0]
    p_f1.text = "Team: 楊濬嘉 (1140366) · 張澤宇 (1140309) · 游峻愷 (1140460)   |   Alibaba Cluster Trace 2017"
    p_f1.font.name = FONT_NAME
    p_f1.font.size = Pt(11.5)
    p_f1.font.color.rgb = SUBTLE
    set_notes(
        s1,
        "各位老師、同學大家好，今天報告 Topic 2：真實運算系統中的 CPU 與記憶體資源分析，使用 Alibaba Cluster Trace 2017。"
        "我們分析 1,310 台主機、187,962 筆紀錄，並將現象區分為單機 OS 核心行為與叢集排程器決策。",
    )

    # ------------------------------------------------------------------
    # Slide 2: Motivation & Research Questions
    # ------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2, BG_LIGHT)
    add_header(s2, "Motivation & Research Plan", "專題動機與三個核心研究問題（RQ1 – RQ3）", 2)

    lead2 = s2.shapes.add_textbox(Inches(0.65), Inches(1.22), Inches(12.0), Inches(0.5))
    p_l2 = lead2.text_frame.paragraphs[0]
    p_l2.text = "目的：打破「CPU 與記憶體同步變化」與「高使用率＝效能惡化」兩項常見誤解，建立 OS 與排程實證視角。"
    p_l2.font.name = FONT_NAME
    p_l2.font.size = Pt(14)
    p_l2.font.color.rgb = MUTED

    add_card(
        s2, 0.65, 1.88, 3.85, 4.85,
        title="RQ1｜波動、持續性與不平衡",
        accent=CPU_BLUE,
        bullets=[
            "尖峰時段（0–4h）各機器的 CPU 波動幅度有多大？",
            "機器間的資源不平衡程度（Gini、P90/P10）是否集中在極端少數機器？",
            "高 CPU 與高記憶體各自屬於「短暫突發」或「長期駐留」？",
            "長期低負載機器（CPU <= 20%）是否與高突發機器並存？",
        ],
        font_size=13.0,
    )
    add_card(
        s2, 4.74, 1.88, 3.85, 4.85,
        title="RQ2｜相關性、錯配與 Runqueue",
        accent=MEM_ORANGE,
        bullets=[
            "全叢集 CPU–Memory 相關性是否被雙峰分群效應高估？",
            "資源錯配偏向「高記憶體低 CPU」還是「高 CPU 低記憶體」？",
            "高記憶體規格節點（cap_mem = 1.0）實際使用表現如何？",
            "5 分鐘 CPU 使用率與 1 分鐘 load1 在 64 核心門檻的對應關係為何？",
        ],
        font_size=13.0,
    )
    add_card(
        s2, 8.83, 1.88, 3.85, 4.85,
        title="RQ3｜尖峰後區間轉移",
        accent=TEAL,
        bullets=[
            "如何依據雙峰分布界線合理定義低／中／高資源使用率區間？",
            "從 0–4h（Peak）→ 4–8h（Mid）→ 8–12h（Late）機器分布如何轉移？",
            "離峰後 CPU 與記憶體釋放速度有何落差？",
            "如何連結回單機 OS 分時多工與 Linux Page Cache 機制？",
        ],
        font_size=13.0,
    )
    set_notes(
        s2,
        "我們設計三個層層推進的 RQ：RQ1 檢視尖峰波動與持續性；RQ2 檢驗相關性假象、不對稱錯配與 64 核心 Runqueue 飽和；"
        "RQ3 追蹤尖峰退去後的低中高區間轉移，並對照單機 OS 與叢集排程機制。",
    )

    # ------------------------------------------------------------------
    # Slide 3: Task 1 Data Quality Audit
    # ------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3, BG_LIGHT)
    add_header(s3, "Task 1 · Data Quality Audit", "資料完整性查核與 Week 1 疑點驗證", 3)

    add_card(
        s3, 0.65, 1.28, 6.1, 5.45,
        title="server_usage.csv 與 server_event.csv 交叉驗證",
        accent=CPU_BLUE,
        bullets=[
            "原始樣本 187,963 筆（僅 1 筆 machine_id=618 含空值），有效樣本 187,962 筆，覆蓋 11.9 小時（每 5 分鐘共 144 點）。",
            "數值皆位於 0–100% 合法範圍；(machine_id, timestamp) 無重複紀錄。",
            "同步缺漏時間點：335 台不滿 144 筆機器中，334 台同缺 50100s 與 54300s，證實為監控系統同步漏收約 25.5% 機器。",
            "3 台無 usage 機器：比對 server_event 發現 930 連續回報 12 次 softerror (machine_fail)；149 與 602 僅在 t=0 有 add。",
            "實體規格：1,313 台全為 cap_cpu = 64 核心；cap_mem 為 ~0.69（1,300 台）、1.0（12 台）、~0.57（1 台）。",
        ],
        font_size=12.8,
    )
    add_picture_fit(s3, "week1_records_per_machine.png", 6.95, 1.28, 5.73, 5.45)
    set_notes(
        s3,
        "在品質查核階段，我們驗證了 Week 1 留下的三個待確認點：334 台機器同時缺漏 50100 與 54300 秒點屬於監控漏收；"
        "machine_id 930 因連續發生 machine_fail 沒有 usage 資料；且全部 1,313 台節點都是 64 核心架構。",
    )

    # ------------------------------------------------------------------
    # Slide 4: Peak Access Window
    # ------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4, BG_LIGHT)
    add_header(s4, "Peak Access Window", "4 小時滑動視窗選定尖峰期：Hours 0–4", 4)

    add_card(
        s4, 0.65, 1.28, 4.95, 5.45,
        title="尖峰視窗方法與統計對照",
        accent=MEM_ORANGE,
        bullets=[
            "方法：計算每個時間點全叢集平均 CPU，以 4 小時（48 點）滑動視窗找出均值最高區段。",
            "選定結果：0.00h – 4.00h 為尖峰視窗。",
            "尖峰內（0–4h）：平均 CPU 34.8%、記憶體 54.4%。",
            "視窗外（4–12h）：平均 CPU 22.4%、記憶體 46.3%。",
            "全程記憶體 − CPU 差距中位數為 22.4 pp（IQR 20.1–25.0，全距 6.5–34.3）。",
            "研究限制提醒：CPU 自 t=0 起一路緩降，本「尖峰」屬可用視窗內的相對比較。",
        ],
        font_size=12.8,
    )
    add_picture_fit(s4, "week1_peak_window.png", 5.8, 1.28, 6.88, 5.45)
    set_notes(
        s4,
        "我們以 4 小時滑動視窗計算平均 CPU 最高區段，落在開頭 0 到 4 小時（34.8% CPU / 54.4% Mem），"
        "全程記憶體平均皆明顯高出 CPU 約 22.4 個百分點。",
    )

    # ------------------------------------------------------------------
    # Slide 5: Week 2 Bimodal Distribution
    # ------------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s5, BG_LIGHT)
    add_header(s5, "Week 2 · Peak Distribution", "尖峰視窗內的雙峰（Bimodal）資源分布", 5)

    add_picture_fit(s5, "week2_peak_resource_dist.png", 0.65, 1.22, 12.03, 3.44)
    add_card(
        s5, 0.65, 4.80, 5.85, 2.10,
        title="CPU 雙峰分布（平均 34.8%，範圍 0.7%–55.3%）",
        accent=CPU_BLUE,
        bullets=[
            "約 188 台機器集中於 22–27% 次群；約 1,094 台落於 28–50% 主群。",
            "在約 27% 形成明確斷層，引出 Week 3 對資源分群與錯配的檢驗。",
        ],
        font_size=12.0,
    )
    add_card(
        s5, 6.83, 4.80, 5.85, 2.10,
        title="記憶體雙峰分布（平均 54.4%，範圍 4.4%–90.2%）",
        accent=MEM_ORANGE,
        bullets=[
            "清楚分成 30–40% 低群與 45–75% 高群，整體佔用顯著高於 CPU。",
            "推論記憶體較可能是叢集排程下的首要受限資源。",
        ],
        font_size=12.0,
    )
    set_notes(
        s5,
        "Week 2 的分布圖揭露了關鍵的雙峰結構：CPU 在 27% 左右分裂為約 188 台的次群與 1,094 台的主群；"
        "記憶體同樣分裂成 30–40% 與 45–75% 兩群。",
    )

    # ------------------------------------------------------------------
    # Slide 6: RQ1 Variability & Persistence
    # ------------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s6, BG_LIGHT)
    add_header(s6, "RQ1 · Variability & Persistence", "高 CPU 屬短暫突發，高記憶體則是長期駐留", 6)

    add_picture_fit(s6, "week3_rq1_variability_persistence.png", 0.65, 1.22, 12.03, 3.44)
    add_card(
        s6, 0.65, 4.80, 3.85, 2.10,
        title="機器間溫和不平衡",
        accent=INK,
        bullets=[
            "Gini：CPU 0.1062、Mem 0.1054",
            "P90/P10：1.78（CPU）、1.92（Mem）",
            "CPU 平均標準差 4.96 pp（Mem 4.45 pp）",
        ],
        font_size=11.5,
    )
    add_card(
        s6, 4.74, 4.80, 3.85, 2.10,
        title="CPU：短暫突發 + 低負載共存",
        accent=CPU_BLUE,
        bullets=[
            "467 台曾達 CPU >= 50%，僅 3 台維持過半",
            "47 台曾達 >= 60%，0 台維持過半時間",
            "17 台逾 80% 尖峰時間維持 CPU <= 20%",
        ],
        font_size=11.5,
    )
    add_card(
        s6, 8.83, 4.80, 3.85, 2.10,
        title="記憶體：高度長期駐留",
        accent=MEM_ORANGE,
        bullets=[
            "403 台（30.8%）過半尖峰 Mem >= 60%",
            "其中 51 台全程 100% 維持 Mem >= 60%",
            "14 台過半時間處於 Mem >= 70% 高壓區",
        ],
        font_size=11.5,
    )
    set_notes(
        s6,
        "RQ1 證實了不平衡度屬溫和雙峰分散（Gini 約 0.106），而右圖直方圖強烈對比了資源本質：高 CPU 是短暫突發，高記憶體則是長期駐留。",
    )

    # ------------------------------------------------------------------
    # Slide 7: RQ2 Correlation & Mismatch
    # ------------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s7, BG_LIGHT)
    add_header(s7, "RQ2 · Correlation & Mismatch", "雙群效應與單向資源錯配（高記憶體低 CPU）", 7)

    add_picture_fit(s7, "week3_rq2_cpu_mem_mismatch.png", 0.65, 1.22, 12.03, 3.44)
    add_card(
        s7, 0.65, 4.80, 5.85, 2.10,
        title="全域高相關是「雙峰兩群」拉開的假象",
        accent=CPU_BLUE,
        bullets=[
            "全叢集（n=1,310）：Pearson r = 0.824（Spearman rho = 0.653）",
            "主群內部（CPU >= 27%, n=1,098）驟降至 r = 0.422（次群 r = 0.619）",
        ],
        font_size=12.0,
    )
    add_card(
        s7, 6.83, 4.80, 5.85, 2.10,
        title="錯配高度偏向高記憶體低 CPU",
        accent=DANGER_RED,
        bullets=[
            "0 / 1,310 台機器平均 CPU > Memory；273 台（20.8%）差距 >= 25 pp",
            "高 Mem 低 CPU：185 台（14.1%）vs. 反向 3 台（0.2%）；12 台 cap_mem=1.0 僅 9.3% CPU / 29.0% Mem",
        ],
        font_size=11.8,
    )
    set_notes(
        s7,
        "RQ2 左圖顯示所有節點都位於 Mem = CPU 線之上，0 台平均 CPU 高於記憶體；而且全叢集 r=0.824 主要是被兩群拉開，主群內只剩 0.422。",
    )

    # ------------------------------------------------------------------
    # Slide 8: RQ3 Band Shifts
    # ------------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s8, BG_LIGHT)
    add_header(s8, "RQ3 · Cross-Window Band Shifts", "離峰後 CPU 迅速下降，記憶體停留在 40–60% 區間", 8)

    add_picture_fit(s8, "week3_rq3_band_shifts.png", 0.65, 1.22, 12.03, 3.44)
    add_card(
        s8, 0.65, 4.80, 5.85, 2.10,
        title="CPU 區間轉移（<25% / 25–40% / >=40%）",
        accent=CPU_BLUE,
        bullets=[
            "0–4h → 4–8h → 8–12h 高 CPU 比例：19.9% → 0.2% → 0.0%",
            "低 CPU（<25%）比例則由 15.7% → 45.3% → 78.5%，算力迅速釋放",
        ],
        font_size=12.0,
    )
    add_card(
        s8, 6.83, 4.80, 5.85, 2.10,
        title="記憶體區間轉移（<40% / 40–60% / >=60%）",
        accent=MEM_ORANGE,
        bullets=[
            "高記憶體（>=60%）雖從 33.0% → 10.9% → 1.3%",
            "但中記憶體（40–60%）逆勢從 51.1% → 62.1% → 71.1%，高度黏著",
        ],
        font_size=12.0,
    )
    set_notes(
        s8,
        "RQ3 以雙峰切點定義低中高區間。0–4h 到 8–12h 期間，低 CPU 機器激增至 78.5%，但中記憶體區間卻攀升到 71.1%。",
    )

    # ------------------------------------------------------------------
    # Slide 9: OS vs Cluster Scheduler
    # ------------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s9, BG_LIGHT)
    add_header(s9, "Task 4 · OS Interpretation", "釐清「單機 OS 核心行為」與「叢集排程器決策」", 9)

    add_card(
        s9, 0.65, 1.35, 5.85, 5.3,
        title="單機作業系統核心層級（Single-Machine OS）",
        accent=CPU_BLUE,
        bullets=[
            "CPU 即時分時多工（Time-Multiplexing）：CPU 週期不可囤積，一旦可執行執行緒進入睡眠或結束，核心排程器立刻進入 idle，解釋了離峰低 CPU（<25%）暴增至 78.5%。",
            "記憶體狀態駐留與 Page Cache 黏著性：Process heap 惰性回收、常駐系統服務及 Linux Page Cache 機制會持續保留快取與已配置分頁，直到出現壓力才回收，導致 71.1% 節點離峰停在 40–60%。",
            "1 分鐘 load1 vs. 5 分鐘 CPU 平均：load1 能捕捉短時間執行緒喚醒風暴，而 5 分鐘 util_cpu 會將微突發平滑。",
        ],
        font_size=13.0,
    )
    add_card(
        s9, 6.83, 1.35, 5.85, 5.3,
        title="叢集排程器決策層級（Cluster Scheduler）",
        accent=MEM_ORANGE,
        bullets=[
            "異質容量池與隔離策略：雙峰次群與 12 台尖峰低負載的 cap_mem = 1.0 高記憶體節點（9.3% CPU / 29.0% Mem），反映排程器的節點池化與預留隔離。",
            "記憶體先於 CPU 形成配置瓶頸：全叢集無任何機器平均 CPU > 記憶體，且 20.8% 節點 Mem − CPU >= 25 pp，說明實際工作負載調度常受限於靜態記憶體預留空間，使算力保持餘裕。",
            "設計啟示：叢集應採用記憶體感知排程與工作集估算，而非假設 CPU 與記憶體等比例消耗。",
        ],
        font_size=13.0,
    )
    set_notes(
        s9,
        "這頁把現象連結回作業系統核心：CPU 歸零源於分時多工，記憶體黏著源於 Page Cache 與惰性釋放；而雙峰與 12 台高記憶體節點低負載則是叢集排程的資源池與預留結果。",
    )

    # ------------------------------------------------------------------
    # Slide 10: High Util != Poor UX + Limitations
    # ------------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s10, BG_LIGHT)
    add_header(s10, "Performance & Limitations", "為何高使用率 ≠ 效能惡化（load1 > 64）與研究限制", 10)

    add_card(
        s10, 0.65, 1.35, 5.85, 5.3,
        title="Runqueue 飽和實證（64 核心基準）",
        accent=DANGER_RED,
        bullets=[
            "全體 187,962 筆樣本中，util_cpu 與 load1 高度正相關（r = 0.926）。",
            "然而真正超過 64 核心佇列飽和門檻（load1 > 64）僅 297 筆（0.16%，分散於 84 台機器）。",
            "在 load1 > 64 樣本中，5 分鐘平均 CPU 僅 53.9%（最低 30.9%），磁碟使用率 44.5%（與全體 47.1% 相近）。",
            "結論：短時執行緒喚醒微突發（micro-bursts）可把 1 分鐘 load1 推破 64；反之只要 load1 <= 64 且無佇列飢餓，穩態較高的 CPU 使用率代表資源效率佳，不等於使用者體驗惡化。",
        ],
        font_size=12.8,
    )
    add_card(
        s10, 6.83, 1.35, 5.85, 5.3,
        title="研究限制（Study Limitations）",
        accent=INK,
        bullets=[
            "1. 缺乏尖峰前基線：資料自 t = 0h 起即緩降，0–4h 僅為觀察視窗內的相對高峰，無法對照峰前爬升。",
            "2. 5 分鐘取樣粒度限制：無法捕捉毫秒至秒級微突發與請求尾端延遲（tail latency）。",
            "3. 缺少行程與容器拆解：總使用率未分離 Linux Page Cache 與行程 RSS，亦無單一容器 cgroup 限流紀錄。",
            "4. 標準化容量單位：cap_mem 經標準化為 0–1 比例，缺少實際 GiB 容量對照。",
        ],
        font_size=13.0,
    )
    set_notes(
        s10,
        "雖然 util_cpu 與 load1 相關高達 0.926，但突破 64 核心門檻僅佔 0.16%，證實未達佇列飽和前不應把高使用率直接視為效能變差。同時清楚說明四項資料限制。",
    )

    # ------------------------------------------------------------------
    # Slide 11: Conclusion & Reproducibility
    # ------------------------------------------------------------------
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s11, BG_LIGHT)
    add_header(s11, "Conclusion & Reproducibility", "核心結論與可重現性交付總覽", 11)

    add_card(
        s11, 0.65, 1.38, 3.85, 3.4,
        title="結論 1｜記憶體是首要瓶頸",
        accent=MEM_ORANGE,
        bullets=[
            "0 / 1,310 台機器平均 CPU 高於記憶體；20.8% 差距達 25 pp 以上。",
            "30.8% 機器尖峰過半時間 Mem >= 60%，離峰仍有 71.1% 停留 40–60%。",
        ],
        font_size=12.8,
    )
    add_card(
        s11, 4.74, 1.38, 3.85, 3.4,
        title="結論 2｜OS 與排程器分層解讀",
        accent=CPU_BLUE,
        bullets=[
            "單機 OS 解釋 CPU 即時歸零、Page Cache 黏著與微突發（load1 > 64 僅 0.16%）。",
            "叢集排程器解釋雙峰結構與低負載 cap_mem=1.0 隔離資源池。",
        ],
        font_size=12.8,
    )
    add_card(
        s11, 8.83, 1.38, 3.85, 3.4,
        title="結論 3｜完整重現與網站展示",
        accent=TEAL,
        bullets=[
            "python reproduce_all.py 一鍵驗證品質腳本、3 份 Notebooks 與 7 張 PNG 圖表。",
            "雙語靜態網站 index.html 與互動網頁簡報 slides.html 可直接部署至 GitHub Pages。",
        ],
        font_size=12.8,
    )

    thanks = s11.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.65),
        Inches(5.05),
        Inches(12.03),
        Inches(1.65),
    )
    thanks.adjustments[0] = 0.08
    thanks.fill.solid()
    thanks.fill.fore_color.rgb = CPU_SOFT
    thanks.line.color.rgb = CPU_BLUE
    thanks.line.width = Pt(1.2)
    tf_th = thanks.text_frame
    tf_th.vertical_anchor = MSO_ANCHOR.MIDDLE
    p_th = tf_th.paragraphs[0]
    p_th.alignment = PP_ALIGN.CENTER
    p_th.text = "感謝聆聽 · Thank You & Q&A"
    p_th.font.name = FONT_NAME
    p_th.font.size = Pt(24)
    p_th.font.bold = True
    p_th.font.color.rgb = INK

    p_th2 = tf_th.add_paragraph()
    p_th2.alignment = PP_ALIGN.CENTER
    p_th2.text = "楊濬嘉 (1140366) · 張澤宇 (1140309) · 游峻愷 (1140460)   |   index.html · report_zh.html · slides.html"
    p_th2.font.name = MONO_FONT
    p_th2.font.size = Pt(11.5)
    p_th2.font.color.rgb = CPU_BLUE

    set_notes(
        s11,
        "總結本研究三大重點：記憶體優先受限且離峰高度黏著、單機 OS 與叢集排程雙層視角、以及可完全透過 reproduce_all.py 重現的網站與報告交付。謝謝大家！",
    )

    prs.save(OUT_PATH)
    print(f"Generated {OUT_PATH.name} with {len(prs.slides)} slides.")


if __name__ == "__main__":
    build()
