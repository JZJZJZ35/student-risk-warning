# -*- coding: utf-8 -*-
from pathlib import Path

from PIL import Image, ImageDraw
import win32com.client


PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_PPT = PROJECT_DIR / "学业风险预测项目演示.pptx"
SCREENSHOT_PAGE2 = PROJECT_DIR / "screenshot_page2.png"
SCREENSHOT_PAGE3 = PROJECT_DIR / "screenshot_page3.png"


SLIDE_W = 960
SLIDE_H = 540

MARGIN_X = 46
TITLE_Y = 34
FOOTER_Y = 507

GREEN_DARK = "#056040"
GREEN = "#00723E"
GREEN_MID = "#63AA70"
GREEN_LIGHT = "#E2F4E8"
GREEN_PALE = "#F3FFFA"
GREY_BG = "#F4F6F8"
GREY_LINE = "#D3DCE6"
GREY_TEXT = "#69737D"
TEXT = "#2B2F33"
WHITE = "#FFFFFF"


def rgb(hex_color):
    value = hex_color.strip("#")
    r = int(value[0:2], 16)
    g = int(value[2:4], 16)
    b = int(value[4:6], 16)
    return r + (g << 8) + (b << 16)


def set_font(text_range, size, color=TEXT, bold=False):
    font = text_range.Font
    font.Name = "Microsoft YaHei"
    try:
        font.NameFarEast = "Microsoft YaHei"
    except Exception:
        pass
    font.Size = size
    font.Color.RGB = rgb(color)
    font.Bold = -1 if bold else 0


def add_text(slide, text, left, top, width, height, size=18, color=TEXT, bold=False, align=1):
    shape = slide.Shapes.AddTextbox(1, left, top, width, height)
    shape.TextFrame.MarginLeft = 4
    shape.TextFrame.MarginRight = 4
    shape.TextFrame.MarginTop = 2
    shape.TextFrame.MarginBottom = 2
    shape.TextFrame.TextRange.Text = text
    set_font(shape.TextFrame.TextRange, size, color, bold)
    shape.TextFrame.TextRange.ParagraphFormat.Alignment = align
    return shape


def add_rect(slide, left, top, width, height, fill=WHITE, line=GREY_LINE, radius=True, weight=1):
    shape_type = 5 if radius else 1
    shape = slide.Shapes.AddShape(shape_type, left, top, width, height)
    shape.Fill.ForeColor.RGB = rgb(fill)
    shape.Line.ForeColor.RGB = rgb(line)
    shape.Line.Weight = weight
    return shape


def add_line(slide, x1, y1, x2, y2, color=GREEN, weight=2):
    line = slide.Shapes.AddLine(x1, y1, x2, y2)
    line.Line.ForeColor.RGB = rgb(color)
    line.Line.Weight = weight
    return line


def set_background(slide):
    slide.FollowMasterBackground = False
    slide.Background.Fill.ForeColor.RGB = rgb(GREY_BG)


def add_footer(slide, page_no):
    add_line(slide, MARGIN_X, FOOTER_Y - 6, SLIDE_W - MARGIN_X, FOOTER_Y - 6, GREY_LINE, 1)
    add_text(slide, "第一个模型项目：学业风险预测", MARGIN_X, FOOTER_Y, 300, 18, 9, GREY_TEXT)
    add_text(slide, f"{page_no:02d} / 05", SLIDE_W - 110, FOOTER_Y, 70, 18, 9, GREY_TEXT, align=3)


def add_title(slide, number, title, subtitle=None):
    add_text(slide, f"{number:02d}", MARGIN_X, TITLE_Y - 2, 48, 32, 23, GREEN_DARK, True)
    add_text(slide, title, MARGIN_X + 56, TITLE_Y, 470, 32, 24, GREEN_DARK, True)
    if subtitle:
        add_text(slide, subtitle, MARGIN_X + 58, TITLE_Y + 40, 600, 22, 11, GREY_TEXT)
        line_y = TITLE_Y + 66
    else:
        line_y = TITLE_Y + 48
    add_line(slide, MARGIN_X, line_y, SLIDE_W - MARGIN_X, line_y, GREEN, 3)


def add_placeholder(slide, left, top, width, height, label, note):
    box = add_rect(slide, left, top, width, height, fill=GREEN_PALE, line=GREEN_MID, radius=True, weight=1.5)
    try:
        box.Line.DashStyle = 4
    except Exception:
        pass
    add_text(slide, label, left + 18, top + 18, width - 36, 28, 17, GREEN_DARK, True, align=2)
    add_text(slide, note, left + 26, top + height / 2 - 18, width - 52, 46, 13, GREY_TEXT, align=2)
    return box


def make_rounded_image(image_path, display_scale, slide_radius=26):
    rounded_path = image_path.with_name(f"{image_path.stem}_rounded.png")
    source_radius = max(24, int(slide_radius / display_scale))

    if rounded_path.exists() and rounded_path.stat().st_mtime >= image_path.stat().st_mtime:
        return rounded_path

    with Image.open(image_path).convert("RGBA") as image:
        w, h = image.size
        radius = min(source_radius, w // 2, h // 2)
        mask = Image.new("L", (w, h), 0)
        draw = ImageDraw.Draw(mask)
        draw.rounded_rectangle((0, 0, w, h), radius=radius, fill=255)
        image.putalpha(mask)
        image.save(rounded_path)

    return rounded_path


def add_image_or_placeholder(slide, image_path, left, top, width, height, label, note):
    if image_path.exists():
        add_rect(slide, left, top, width, height, fill=WHITE, line=GREEN_MID, radius=True, weight=1)
        with Image.open(image_path) as image:
            image_w, image_h = image.size
        scale = min(width / image_w, height / image_h)
        final_w = image_w * scale
        final_h = image_h * scale
        final_left = left + (width - final_w) / 2
        final_top = top + (height - final_h) / 2
        rounded_image_path = make_rounded_image(image_path, scale)
        slide.Shapes.AddPicture(str(rounded_image_path), False, True, final_left, final_top, final_w, final_h)
        frame = add_rect(slide, left, top, width, height, fill=WHITE, line=GREEN_MID, radius=True, weight=1)
        frame.Fill.Visible = 0
        return
    add_placeholder(slide, left, top, width, height, label, note)


def make_slide1(pres):
    slide = pres.Slides.Add(1, 12)
    set_background(slide)
    add_text(slide, "学业风险预测模型项目", 72, 78, 520, 52, 34, GREEN_DARK, True)
    add_text(slide, "基于学生问卷数据的机器学习实践", 75, 136, 450, 26, 17, GREY_TEXT)
    add_text(slide, "目标：根据学习时长、睡眠时长、压力评分、性别和年级，预测学生是否存在较高学业风险。", 75, 178, 560, 48, 16, TEXT)

    add_rect(slide, 650, 72, 218, 310, fill=WHITE, line=GREY_LINE, radius=True, weight=1.2)
    add_text(slide, "项目流程", 678, 98, 160, 28, 19, GREEN_DARK, True, align=2)
    flow = [("学生数据", 690, 150), ("特征处理", 690, 205), ("模型训练", 690, 260), ("风险预测", 690, 315)]
    for i, (label, x, y) in enumerate(flow):
        add_rect(slide, x, y, 138, 35, fill=GREEN_PALE, line=GREEN_MID, radius=True, weight=1.2)
        add_text(slide, label, x, y + 7, 138, 18, 13, GREEN_DARK, True, align=2)
        if i < len(flow) - 1:
            add_line(slide, x + 69, y + 38, x + 69, y + 52, GREEN, 2)

    add_rect(slide, 74, 265, 520, 80, fill=GREEN_LIGHT, line=GREEN_LIGHT, radius=True)
    add_text(slide, "高风险定义", 100, 282, 120, 24, 15, GREEN_DARK, True)
    add_text(slide, "高风险 = 1：成绩 < 75\n高风险 = 0：成绩 >= 75", 100, 310, 270, 40, 14, TEXT)
    add_text(slide, "输出：预测类别 + 高风险概率", 374, 304, 190, 24, 14, GREEN_DARK, True)
    add_footer(slide, 1)


def make_slide2(pres):
    slide = pres.Slides.Add(2, 12)
    set_background(slide)
    add_title(slide, 2, "项目结构与运行流程", "展示项目文件、训练脚本和模型生成过程")

    add_image_or_placeholder(
        slide,
        SCREENSHOT_PAGE2,
        58,
        118,
        535,
        337,
        "真实截图：项目结构 + 训练运行结果",
        "请将 VSCode 截图保存为 screenshot_page2.png 后重新生成",
    )

    add_rect(slide, 620, 112, 270, 310, fill=WHITE, line=GREY_LINE, radius=True)
    add_text(slide, "运行顺序", 648, 135, 180, 26, 19, GREEN_DARK, True)
    steps = [
        ("1", "读取 survey_data.csv"),
        ("2", "创建高风险标签"),
        ("3", "训练 LogisticRegression"),
        ("4", "输出评估结果"),
        ("5", "保存模型与风险名单"),
    ]
    for i, (num, text) in enumerate(steps):
        y = 178 + i * 42
        add_rect(slide, 650, y, 28, 28, fill=GREEN, line=GREEN, radius=True)
        add_text(slide, num, 650, y + 5, 28, 14, 12, WHITE, True, align=2)
        add_text(slide, text, 690, y + 3, 170, 20, 13, TEXT)

    add_rect(slide, 640, 390, 225, 36, fill=GREEN_LIGHT, line=GREEN_LIGHT, radius=True)
    add_text(slide, "python student_risk_warning.py", 650, 400, 205, 16, 10, GREEN_DARK, True, align=2)
    add_footer(slide, 2)


def make_slide3(pres):
    slide = pres.Slides.Add(3, 12)
    set_background(slide)
    add_title(slide, 3, "新学生风险预测演示", "命令行输入学生信息，输出风险类别与概率")

    add_image_or_placeholder(
        slide,
        SCREENSHOT_PAGE3,
        148,
        120,
        664,
        376,
        "真实截图：预测脚本运行结果",
        "请将 PowerShell 预测截图保存为 screenshot_page3.png 后重新生成",
    )
    add_footer(slide, 3)


def make_slide4(pres):
    slide = pres.Slides.Add(4, 12)
    set_background(slide)
    add_title(slide, 4, "模型评估与阈值解释", "不仅看准确率，也要关注高风险学生是否被漏报")

    add_rect(slide, 70, 118, 340, 300, fill=WHITE, line=GREY_LINE, radius=True)
    add_text(slide, "混淆矩阵", 95, 142, 140, 24, 18, GREEN_DARK, True)
    matrix_left, matrix_top, cell = 128, 185, 76
    vals = [["2", "0"], ["0", "1"]]
    fills = [[GREEN_MID, GREEN_PALE], [GREEN_PALE, GREEN_MID]]
    for r in range(2):
        for c in range(2):
            add_rect(slide, matrix_left + c * cell, matrix_top + r * cell, cell - 3, cell - 3, fill=fills[r][c], line=WHITE, radius=False)
            add_text(slide, vals[r][c], matrix_left + c * cell, matrix_top + r * cell + 23, cell - 3, 20, 20, GREEN_DARK if vals[r][c] == "0" else WHITE, True, align=2)
    add_text(slide, "真实 0 / 1 与预测 0 / 1 的交叉统计", 96, 355, 255, 18, 11, GREY_TEXT)

    add_rect(slide, 450, 118, 440, 300, fill=WHITE, line=GREY_LINE, radius=True)
    add_text(slide, "评估重点", 478, 145, 130, 24, 18, GREEN_DARK, True)
    add_text(slide, "准确率：整体预测是否正确\nRecall：高风险学生是否被漏报\nAUC：模型区分高低风险的能力", 480, 185, 300, 84, 15, TEXT)

    add_text(slide, "阈值越低，模型越敏感", 480, 292, 210, 22, 16, GREEN_DARK, True)
    add_rect(slide, 482, 328, 305, 16, fill="#E6EEE9", line="#E6EEE9", radius=True)
    add_rect(slide, 482, 328, 125, 16, fill=GREEN_MID, line=GREEN_MID, radius=True)
    add_rect(slide, 594, 319, 30, 34, fill=GREEN, line=GREEN, radius=True)
    add_text(slide, "0.3 更敏感", 480, 354, 90, 16, 10, GREY_TEXT)
    add_text(slide, "0.5 默认", 735, 354, 80, 16, 10, GREY_TEXT)
    add_footer(slide, 4)


def make_slide5(pres):
    slide = pres.Slides.Add(5, 12)
    set_background(slide)
    add_title(slide, 5, "项目成果与后续改进", "完成从数据到模型、再到风险名单输出的完整闭环")

    add_rect(slide, 62, 112, 505, 322, fill=WHITE, line=GREY_LINE, radius=True)
    add_text(slide, "高风险名单示例", 90, 138, 180, 26, 18, GREEN_DARK, True)
    headers = ["学生ID", "性别", "年级", "成绩", "高风险概率"]
    rows = [
        ["6", "男", "研三", "65", "89.52%"],
        ["4", "男", "研二", "70", "76.49%"],
        ["10", "男", "研三", "68", "75.62%"],
    ]
    start_x, start_y = 90, 185
    col_w = [70, 60, 70, 70, 120]
    x = start_x
    for i, h in enumerate(headers):
        add_rect(slide, x, start_y, col_w[i], 28, fill=GREEN_LIGHT, line=WHITE, radius=False)
        add_text(slide, h, x + 2, start_y + 7, col_w[i] - 4, 12, 10, GREEN_DARK, True, align=2)
        x += col_w[i]
    for r, row in enumerate(rows):
        x = start_x
        y = start_y + 28 + r * 30
        for i, value in enumerate(row):
            add_rect(slide, x, y, col_w[i], 30, fill=GREEN_PALE if r % 2 == 0 else WHITE, line=GREY_LINE, radius=False)
            add_text(slide, value, x + 2, y + 8, col_w[i] - 4, 12, 11, TEXT, align=2)
            x += col_w[i]
    add_text(slide, "输出文件：student_risk_prediction_results_from_script.xlsx", 90, 322, 380, 18, 11, GREY_TEXT)

    add_rect(slide, 610, 112, 280, 322, fill=WHITE, line=GREY_LINE, radius=True)
    add_text(slide, "已完成", 638, 138, 130, 26, 18, GREEN_DARK, True)
    done = ["数据读取与清洗", "模型训练与评估", "命令行风险预测", "Excel 预警名单导出", "模型文件保存"]
    for i, item in enumerate(done):
        y = 182 + i * 40
        add_rect(slide, 642, y, 20, 20, fill=GREEN, line=GREEN, radius=True)
        add_text(slide, "✓", 642, y + 2, 20, 12, 10, WHITE, True, align=2)
        add_text(slide, item, 674, y - 1, 170, 20, 13, TEXT)
    add_rect(slide, 640, 390, 220, 34, fill=GREEN_LIGHT, line=GREEN_LIGHT, radius=True)
    add_text(slide, "下一步：扩大样本、优化模型", 660, 399, 180, 14, 11, GREEN_DARK, True, align=2)
    add_footer(slide, 5)


def main():
    ppt = win32com.client.Dispatch("PowerPoint.Application")
    presentation = ppt.Presentations.Add(False)
    presentation.PageSetup.SlideWidth = SLIDE_W
    presentation.PageSetup.SlideHeight = SLIDE_H

    make_slide1(presentation)
    make_slide2(presentation)
    make_slide3(presentation)
    make_slide4(presentation)
    make_slide5(presentation)

    if OUTPUT_PPT.exists():
        OUTPUT_PPT.unlink()

    presentation.SaveAs(str(OUTPUT_PPT))
    presentation.Close()
    ppt.Quit()
    print(OUTPUT_PPT)


if __name__ == "__main__":
    main()
