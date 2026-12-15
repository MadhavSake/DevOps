"""Small helper library that builds 16:9 .pptx decks for the course.

Slide types: title, bullets, table, code. Each helper warns when the text
probably will not fit on the slide, so content stays readable.
"""
import math
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

NAVY = RGBColor(0x0B, 0x1F, 0x3A)
BLUE = RGBColor(0x1F, 0x6F, 0xEB)
LIGHT = RGBColor(0xF5, 0xF7, 0xFA)
TEXT = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x64, 0x74, 0x8B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CODE_BG = RGBColor(0x0F, 0x17, 0x2A)
CODE_FG = RGBColor(0xE2, 0xE8, 0xF0)
ROW_ALT = RGBColor(0xE8, 0xEE, 0xF7)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
BODY_LEFT = Inches(0.7)
BODY_W = Inches(11.93)
BODY_TOP = Inches(1.55)
BODY_H = Inches(5.2)


class Deck:
    def __init__(self, class_label):
        self.prs = Presentation()
        self.prs.slide_width = SLIDE_W
        self.prs.slide_height = SLIDE_H
        self.class_label = class_label
        self.count = 0
        self.warnings = []

    # ---- internal helpers -------------------------------------------------
    def _blank(self):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.count += 1
        return slide

    def _rect(self, slide, x, y, w, h, color):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        return shape

    def _text(self, slide, x, y, w, h, text, size, color=TEXT, bold=False,
              align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font="Calibri"):
        box = slide.shapes.add_textbox(x, y, w, h)
        tf = box.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        p = tf.paragraphs[0]
        p.alignment = align
        run = p.add_run()
        run.text = text
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = font
        return box

    def _chrome(self, slide, title):
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = WHITE
        self._rect(slide, 0, 0, SLIDE_W, Inches(1.2), NAVY)
        self._rect(slide, 0, Inches(1.2), SLIDE_W, Inches(0.06), BLUE)
        self._text(slide, BODY_LEFT, Inches(0.2), BODY_W, Inches(0.85), title,
                   32, WHITE, True, anchor=MSO_ANCHOR.MIDDLE)
        self._text(slide, BODY_LEFT, Inches(7.05), Inches(9), Inches(0.35),
                   f"DevOps in 13 Weeks  |  {self.class_label}", 12, MUTED)
        self._text(slide, Inches(11.6), Inches(7.05), Inches(1.0), Inches(0.35),
                   str(self.count), 12, MUTED, align=PP_ALIGN.RIGHT)

    def _check(self, title, lines, limit):
        if lines > limit:
            self.warnings.append(f"slide {self.count} '{title}': ~{lines} lines, limit {limit}")

    # ---- public slide types ----------------------------------------------
    def title_slide(self, title, subtitle, meta):
        slide = self._blank()
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = NAVY
        self._rect(slide, Inches(0.7), Inches(3.55), Inches(1.6), Inches(0.08), BLUE)
        self._text(slide, Inches(0.7), Inches(1.5), Inches(11.9), Inches(1.9),
                   title, 48, WHITE, True, anchor=MSO_ANCHOR.BOTTOM)
        self._text(slide, Inches(0.7), Inches(3.8), Inches(11.9), Inches(1.0),
                   subtitle, 24, RGBColor(0xCB, 0xD5, 0xE1))
        self._text(slide, Inches(0.7), Inches(6.4), Inches(11.9), Inches(0.5),
                   meta, 16, RGBColor(0x94, 0xA3, 0xB8))

    def bullets(self, title, items, size=24):
        """items: list of str or (str, [sub items])."""
        slide = self._blank()
        self._chrome(slide, title)
        box = slide.shapes.add_textbox(BODY_LEFT, BODY_TOP, BODY_W, BODY_H)
        tf = box.text_frame
        tf.word_wrap = True
        chars_per_line = int(11.9 * 72 / (size * 0.52))
        lines = 0
        first = True
        for item in items:
            text, subs = (item, []) if isinstance(item, str) else item
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.space_after = Pt(8)
            run = p.add_run()
            run.text = "\u2022  " + text
            run.font.size = Pt(size)
            run.font.color.rgb = TEXT
            run.font.name = "Calibri"
            lines += math.ceil((len(text) + 3) / chars_per_line)
            for sub in subs:
                sp = tf.add_paragraph()
                sp.level = 1
                sp.space_after = Pt(4)
                sr = sp.add_run()
                sr.text = "\u2013  " + sub
                sr.font.size = Pt(size - 4)
                sr.font.color.rgb = MUTED
                sr.font.name = "Calibri"
                lines += math.ceil((len(sub) + 3) / (chars_per_line * 1.15))
        limit = int(BODY_H / Pt(size * 1.45)) - 0
        self._check(title, lines, limit)

    def table(self, title, header, rows, col_widths=None, size=None):
        slide = self._blank()
        self._chrome(slide, title)
        n_rows = len(rows) + 1
        n_cols = len(header)
        if size is None:
            size = 20 if n_rows <= 5 else 18 if n_rows <= 7 else 16 if n_rows <= 9 else 14
        total_w = BODY_W
        if col_widths is None:
            col_widths = [1.0 / n_cols] * n_cols
        shape = slide.shapes.add_table(n_rows, n_cols, BODY_LEFT, BODY_TOP,
                                       total_w, Inches(0.5) * n_rows)
        tbl = shape.table
        for i, frac in enumerate(col_widths):
            tbl.columns[i].width = int(total_w * frac)
        est_height = 0.0
        for r in range(n_rows):
            cells = header if r == 0 else rows[r - 1]
            row_lines = 1
            for c in range(n_cols):
                cell = tbl.cell(r, c)
                cell.margin_left = cell.margin_right = Inches(0.1)
                cell.margin_top = cell.margin_bottom = Inches(0.05)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                run = p.add_run()
                run.text = cells[c]
                run.font.size = Pt(size)
                run.font.name = "Calibri"
                cell.fill.solid()
                if r == 0:
                    cell.fill.fore_color.rgb = BLUE
                    run.font.bold = True
                    run.font.color.rgb = WHITE
                else:
                    cell.fill.fore_color.rgb = ROW_ALT if r % 2 == 0 else WHITE
                    run.font.color.rgb = TEXT
                cpl = max(1, int(total_w / 914400 * col_widths[c] * 72 / (size * 0.5)) - 2)
                row_lines = max(row_lines, math.ceil(len(cells[c]) / cpl))
            est_height += row_lines * size * 1.3 + 14
        if est_height > BODY_H / 12700:
            self.warnings.append(f"slide {self.count} '{title}': table ~{int(est_height)}pt tall, limit {int(BODY_H / 12700)}pt")

    def code(self, title, code, caption=None, size=18):
        slide = self._blank()
        self._chrome(slide, title)
        top = BODY_TOP
        if caption:
            self._text(slide, BODY_LEFT, top, BODY_W, Inches(0.5), caption, 20, MUTED)
            top += Inches(0.6)
        height = SLIDE_H - top - Inches(0.65)
        bg = self._rect(slide, BODY_LEFT, top, BODY_W, height, CODE_BG)
        box = slide.shapes.add_textbox(BODY_LEFT + Inches(0.2), top + Inches(0.15),
                                       BODY_W - Inches(0.4), height - Inches(0.3))
        tf = box.text_frame
        tf.word_wrap = True
        code_lines = code.strip("\n").split("\n")
        cpl = int((11.5 * 72) / (size * 0.6))
        total = 0
        for i, line in enumerate(code_lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            run = p.add_run()
            run.text = line if line else " "
            run.font.size = Pt(size)
            run.font.name = "Consolas"
            run.font.color.rgb = CODE_FG
            total += max(1, math.ceil(len(line) / cpl))
        limit = int((height - Inches(0.3)) / Pt(size * 1.25))
        self._check(title, total, limit)

    # ---- drawing primitives for diagrams and pictures --------------------
    def canvas(self, title):
        slide = self._blank()
        self._chrome(slide, title)
        return slide

    def box(self, slide, x, y, w, h, text, fill=BLUE, color=WHITE, size=18,
            bold=True, shape=MSO_SHAPE.ROUNDED_RECTANGLE, line=None):
        s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        s.fill.solid()
        s.fill.fore_color.rgb = fill
        if line is None:
            s.line.fill.background()
        else:
            s.line.color.rgb = line
            s.line.width = Pt(2)
        tf = s.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        for i, part in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = part
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
            r.font.name = "Calibri"
        longest = max(len(t) for t in text.split("\n"))
        if longest * size * 0.55 > w * 72 - 10:
            self.warnings.append(f"slide {self.count}: box text '{text[:20]}' may overflow")
        return s

    def label(self, slide, x, y, w, h, text, size=16, color=MUTED, bold=False,
              align=PP_ALIGN.CENTER):
        return self._text(slide, Inches(x), Inches(y), Inches(w), Inches(h), text,
                          size, color, bold, align=align)

    def arrow(self, slide, x1, y1, x2, y2, color=MUTED, width=3, head=True):
        from pptx.enum.shapes import MSO_CONNECTOR
        from pptx.oxml.ns import qn
        from lxml import etree
        c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                       Inches(x2), Inches(y2))
        c.line.color.rgb = color
        c.line.width = Pt(width)
        if head:
            ln = c.line._get_or_add_ln()
            tail = etree.SubElement(ln, qn("a:tailEnd"))
            tail.set("type", "triangle")
        return c

    def picture(self, title, path, caption=None):
        from PIL import Image
        slide = self._blank()
        self._chrome(slide, title)
        with Image.open(path) as im:
            iw, ih = im.size
        max_w, max_h = BODY_W, BODY_H - (Inches(0.45) if caption else 0)
        scale = min(max_w / iw, max_h / ih)
        w, h = int(iw * scale), int(ih * scale)
        x = BODY_LEFT + int((BODY_W - w) / 2)
        slide.shapes.add_picture(path, x, BODY_TOP - Inches(0.05), w, h)
        if caption:
            self._text(slide, BODY_LEFT, BODY_TOP + h + Inches(0.02), BODY_W, Inches(0.4),
                       caption, 16, MUTED, align=PP_ALIGN.CENTER)

    def save(self, path):
        self.prs.save(path)
        return self.warnings
