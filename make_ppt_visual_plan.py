# -*- coding: utf-8 -*-
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUT_PATH = Path.cwd() / "ppt_visual_plan_template_style.png"

W, H = 1920, 1320
img = Image.new("RGB", (W, H), "#F4F6F8")
d = ImageDraw.Draw(img)

font_paths = [
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
    r"C:\Windows\Fonts\simsun.ttc",
]


def get_font(size):
    for path in font_paths:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


font_title = get_font(46)
font_sub = get_font(23)
font_slide_title = get_font(28)
font_h = get_font(20)
font_body = get_font(17)
font_small = get_font(14)
font_code = get_font(15)

blue = "#00723E"
deep = "#056040"
light_blue = "#E2F4E8"
very_light = "#F3FFFA"
dark = "#2B2F33"
muted = "#69737D"
white = "#FFFFFF"
accent = "#63AA70"


def shadow_box(x, y, w, h, radius=12):
    d.rounded_rectangle((x + 8, y + 10, x + w + 8, y + h + 10), radius=radius, fill="#D5DDE6")
    d.rounded_rectangle((x, y, x + w, y + h), radius=radius, fill=white, outline="#C7D2DE", width=2)


def draw_slide_frame(x, y, num, title):
    slide_w, slide_h = 540, 304
    shadow_box(x, y, slide_w, slide_h, 12)
    d.rounded_rectangle((x, y, x + slide_w, y + 50), radius=12, fill=light_blue)
    d.rectangle((x, y + 30, x + slide_w, y + 50), fill=light_blue)
    d.rectangle((x, y, x + 8, y + slide_h), fill=blue)
    d.text((x + 22, y + 13), f"0{num}  {title}", font=font_slide_title, fill=deep)
    d.text((x + slide_w - 150, y + slide_h - 24), "学业风险预测", font=font_small, fill=muted)


def draw_text_lines(lines, x, y, line_h=27):
    for i, line in enumerate(lines):
        d.text((x, y + i * line_h), line, font=font_body, fill=dark)


def placeholder(x, y, w, h, label, sub=""):
    d.rounded_rectangle((x, y, x + w, y + h), radius=8, fill="#F7FAFC", outline="#BFD2E5", width=2)
    d.rectangle((x, y, x + w, y + 28), fill=very_light)
    d.text((x + 12, y + 6), label, font=font_small, fill=deep)
    if sub:
        d.text((x + 18, y + h // 2 - 8), sub, font=font_h, fill=muted)


d.text((70, 48), "学业风险预测项目 PPT 可视化方案", font=font_title, fill=deep)
d.text((74, 110), "正式 · 学术专业 · 简洁统一 · 模板绿色/浅灰配色 · 5页以内", font=font_sub, fill=muted)
d.rounded_rectangle((70, 154, 1850, 160), radius=3, fill=blue)

slide_w, slide_h = 540, 304
positions = [
    (80, 205),
    (690, 205),
    (1300, 205),
    (385, 610),
    (995, 610),
]

# Slide 1
x, y = positions[0]
draw_slide_frame(x, y, 1, "项目概览")
d.text((x + 35, y + 78), "学业风险预测模型项目", font=get_font(27), fill=deep)
d.text((x + 37, y + 118), "基于学生问卷数据的机器学习实践", font=font_h, fill=muted)
fx, fy = x + 40, y + 165
nodes = [("学生数据", fx, fy), ("特征处理", fx + 120, fy), ("模型训练", fx + 240, fy), ("风险预测", fx + 360, fy)]
for i, (txt, nx, ny) in enumerate(nodes):
    d.rounded_rectangle((nx, ny, nx + 92, ny + 48), radius=10, fill=very_light, outline=accent, width=2)
    d.text((nx + 13, ny + 14), txt, font=font_small, fill=deep)
    if i < len(nodes) - 1:
        d.line((nx + 94, ny + 24, nx + 116, ny + 24), fill=blue, width=3)
        d.polygon([(nx + 116, ny + 24), (nx + 108, ny + 19), (nx + 108, ny + 29)], fill=blue)
d.rounded_rectangle((x + 38, y + 235, x + 498, y + 266), radius=8, fill=light_blue)
d.text((x + 52, y + 242), "目标：提前识别成绩低于 75 分的高风险学生", font=font_body, fill=deep)

# Slide 2
x, y = positions[1]
draw_slide_frame(x, y, 2, "项目结构与运行")
placeholder(x + 30, y + 70, 305, 178, "真实截图区域", "VSCode 文件夹 + 终端运行训练脚本")
for i, txt in enumerate(["1  读取数据", "2  训练模型", "3  生成名单", "4  保存模型"]):
    yy = y + 76 + i * 43
    d.rounded_rectangle((x + 360, yy, x + 505, yy + 30), radius=7, fill=light_blue if i % 2 == 0 else "#EEF4F1")
    d.text((x + 374, yy + 6), txt, font=font_small, fill=deep)
d.text((x + 365, y + 230), "训练命令", font=font_small, fill=deep)
d.text((x + 365, y + 250), "student_risk_warning.py", font=font_code, fill=muted)

# Slide 3
x, y = positions[2]
draw_slide_frame(x, y, 3, "预测输入与输出")
placeholder(x + 28, y + 68, 482, 155, "真实截图区域", "PowerShell 预测高风险/低风险结果")
for i, (label, val) in enumerate([("输入", "五项学生信息"), ("输出", "类别 / 概率 / 结论")]):
    bx = x + 35 + i * 245
    d.rounded_rectangle((bx, y + 238, bx + 225, y + 278), radius=8, fill=very_light, outline="#C9D8E8")
    d.text((bx + 12, y + 247), label, font=font_h, fill=deep)
    d.text((bx + 12, y + 265), val, font=font_small, fill=muted)

# Slide 4
x, y = positions[3]
draw_slide_frame(x, y, 4, "模型评估")
mx, my, cell = x + 48, y + 82, 58
vals = [[2, 0], [0, 1]]
for r in range(2):
    for c in range(2):
        color = "#63AA70" if vals[r][c] else "#EFF7F2"
        d.rectangle((mx + c * cell, my + r * cell, mx + (c + 1) * cell, my + (r + 1) * cell), fill=color, outline=white, width=3)
        d.text((mx + c * cell + 23, my + r * cell + 17), str(vals[r][c]), font=font_h, fill=deep)
d.text((mx - 6, my - 28), "混淆矩阵", font=font_h, fill=deep)
d.text((mx + 2, my + 132), "查看预测对错", font=font_small, fill=muted)
d.text((x + 235, y + 84), "阈值控制预警敏感度", font=font_h, fill=deep)
d.rounded_rectangle((x + 238, y + 125, x + 480, y + 142), radius=8, fill="#E6EEE9")
d.rounded_rectangle((x + 238, y + 125, x + 342, y + 142), radius=8, fill=accent)
d.ellipse((x + 330, y + 117, x + 350, y + 150), fill=blue)
d.text((x + 238, y + 153), "0.3 更敏感", font=font_small, fill=muted)
d.text((x + 395, y + 153), "0.5 默认", font=font_small, fill=muted)
draw_text_lines(["准确率：整体表现", "Recall：关注漏报", "AUC：区分能力"], x + 238, y + 195, line_h=28)

# Slide 5
x, y = positions[4]
draw_slide_frame(x, y, 5, "成果总结")
placeholder(x + 36, y + 72, 260, 150, "生成图片", "高风险名单 / Excel 结果表")
items = ["完成数据读取与清洗", "完成模型训练与保存", "支持命令行预测", "可导出预警名单"]
for i, item in enumerate(items):
    yy = y + 78 + i * 38
    d.ellipse((x + 330, yy + 4, x + 348, yy + 22), fill=blue)
    d.text((x + 335, yy + 2), "✓", font=font_small, fill=white)
    d.text((x + 360, yy + 2), item, font=font_body, fill=dark)
d.rounded_rectangle((x + 330, y + 235, x + 500, y + 268), radius=8, fill=light_blue)
d.text((x + 347, y + 242), "下一步：扩大样本、优化模型", font=font_small, fill=deep)

note_y = 1045
d.rounded_rectangle((70, note_y, 1850, note_y + 200), radius=18, fill=white, outline="#D3DCE6", width=2)
d.text((100, note_y + 28), "截图需求（生成 PPT 后你再截）：", font=get_font(28), fill=deep)
d.text((110, note_y + 78), "第 2 页：VSCode 左侧文件列表 + 终端运行 student_risk_warning.py 的结果", font=font_h, fill=dark)
d.text((110, note_y + 116), "第 3 页：PowerShell 运行 predict_student_risk.py 的高风险/低风险预测结果", font=font_h, fill=dark)
d.text((110, note_y + 154), "其余页面的流程图、混淆矩阵、阈值示意图、成果表格由我生成。", font=font_h, fill=muted)

img.save(OUT_PATH)
print(OUT_PATH)
