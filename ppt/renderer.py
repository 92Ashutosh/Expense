"""
Styled PowerPoint renderer.
"""

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.util import Inches, Pt

from ppt.chart_renderer import ChartRenderer
from ppt.theme_manager import ThemeManager
from services.image_service import ImageService


class PresentationRenderer:

    SLIDE_W = Inches(13.333)
    SLIDE_H = Inches(7.5)
    MARGIN = Inches(0.55)

    def __init__(self):

        self.prs = Presentation()
        self.prs.slide_width = self.SLIDE_W
        self.prs.slide_height = self.SLIDE_H
        self.image_service = ImageService()

    def render(self, deck):

        for index, slide_json in enumerate(
            deck.slides,
            start=1
        ):

            slide_type = slide_json.slide_type

            if slide_type == "title":
                self.render_title(slide_json, deck)
            elif slide_type == "content_with_image":
                self.render_content_with_image(slide_json, index)
            elif slide_type == "comparison_table":
                self.render_comparison_table(slide_json, index)
            elif slide_type == "chart":
                self.render_chart_slide(slide_json, index)
            elif slide_type == "kpi_dashboard":
                self.render_kpi_slide(slide_json, index)
            elif slide_type in {
                "card_grid",
                "executive_summary",
                "swot"
            }:
                self.render_card_grid(slide_json, index)
            elif slide_type in {
                "timeline",
                "roadmap"
            }:
                self.render_timeline(slide_json, index)
            elif slide_type == "recommendation":
                self.render_recommendations(slide_json, index)
            elif slide_type == "thank_you":
                self.render_closing(slide_json, deck)
            else:
                self.render_text_slide(slide_json, index)

        return self.prs

    def render_content_with_image(
        self,
        slide_json,
        index
    ):

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        content = slide_json.content
        lines = self._content_lines(content)

        panel = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            self.MARGIN,
            Inches(1.45),
            Inches(5.25),
            Inches(5.25)
        )
        panel.fill.solid()
        panel.fill.fore_color.rgb = ThemeManager.LIGHT
        panel.line.color.rgb = ThemeManager.SECONDARY
        panel.line.width = Pt(1)

        tf = panel.text_frame
        tf.margin_left = Inches(0.28)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.25)
        tf.word_wrap = True
        tf.clear()

        for line in lines[:8]:
            p = tf.add_paragraph()
            p.text = str(line).lstrip("- ")
            ThemeManager.style_body(p)
            p.space_after = Pt(8)

        query = (
            content.image_search_query
            or content.title
            or self._content_title(slide_json)
        )

        image_path = self.image_service.get_image(query)

        slide.shapes.add_picture(
            image_path,
            Inches(6.2),
            Inches(1.45),
            Inches(6.25),
            Inches(5.25)
        )

    def add_styled_slide(
        self,
        title,
        index=None
    ):

        slide = self.prs.slides.add_slide(
            self.prs.slide_layouts[6]
        )

        bg = slide.background.fill
        bg.solid()
        bg.fore_color.rgb = ThemeManager.LIGHT

        top_bar = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.RECTANGLE,
            0,
            0,
            self.SLIDE_W,
            Inches(0.18)
        )
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = ThemeManager.PRIMARY
        top_bar.line.fill.background()

        accent = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.RECTANGLE,
            0,
            Inches(0.18),
            Inches(1.7),
            Inches(0.08)
        )
        accent.fill.solid()
        accent.fill.fore_color.rgb = ThemeManager.ACCENT
        accent.line.fill.background()

        title_box = slide.shapes.add_textbox(
            self.MARGIN,
            Inches(0.48),
            Inches(10.6),
            Inches(0.55)
        )
        p = title_box.text_frame.paragraphs[0]
        p.text = title
        ThemeManager.style_title(p)

        if index is not None:
            footer = slide.shapes.add_textbox(
                Inches(11.85),
                Inches(7.04),
                Inches(0.85),
                Inches(0.25)
            )
            fp = footer.text_frame.paragraphs[0]
            fp.text = f"{index:02d}"
            fp.alignment = PP_ALIGN.RIGHT
            fp.font.size = Pt(9)
            fp.font.color.rgb = ThemeManager.SECONDARY

        return slide

    def render_title(
        self,
        slide_json,
        deck
    ):

        slide = self.prs.slides.add_slide(
            self.prs.slide_layouts[6]
        )

        bg = slide.background.fill
        bg.solid()
        bg.fore_color.rgb = ThemeManager.PRIMARY

        accent = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.RECTANGLE,
            0,
            Inches(6.96),
            self.SLIDE_W,
            Inches(0.54)
        )
        accent.fill.solid()
        accent.fill.fore_color.rgb = ThemeManager.ACCENT
        accent.line.fill.background()

        title = self._content_title(slide_json)
        subtitle = (
            slide_json.content.subtitle
            or deck.deck_metadata.subtitle
        )

        title_box = slide.shapes.add_textbox(
            Inches(0.78),
            Inches(2.35),
            Inches(10.8),
            Inches(1.2)
        )
        p = title_box.text_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(38)
        p.font.bold = True
        p.font.color.rgb = ThemeManager.LIGHT

        subtitle_box = slide.shapes.add_textbox(
            Inches(0.82),
            Inches(3.72),
            Inches(8.8),
            Inches(0.55)
        )
        sp = subtitle_box.text_frame.paragraphs[0]
        sp.text = subtitle or ""
        sp.font.size = Pt(18)
        sp.font.color.rgb = ThemeManager.LIGHT

        meta = slide.shapes.add_textbox(
            Inches(0.82),
            Inches(6.23),
            Inches(6.8),
            Inches(0.34)
        )
        mp = meta.text_frame.paragraphs[0]
        mp.text = deck.deck_metadata.author
        mp.font.size = Pt(10)
        mp.font.color.rgb = ThemeManager.LIGHT

    def render_text_slide(
        self,
        slide_json,
        index
    ):

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        lines = self._content_lines(slide_json.content)
        if not lines:
            lines = ["Content was generated without renderable text."]

        body = slide.shapes.add_textbox(
            self.MARGIN,
            Inches(1.45),
            Inches(11.85),
            Inches(5.2)
        )
        tf = body.text_frame
        tf.word_wrap = True
        tf.clear()

        for line in lines[:12]:
            p = tf.add_paragraph()
            p.text = line.lstrip("- ")
            p.level = 0
            ThemeManager.style_body(p)
            p.space_after = Pt(8)

    def render_card_grid(
        self,
        slide_json,
        index
    ):

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        cards = self._cards(slide_json.content)
        if not cards:
            self._add_body_panel(
                slide,
                self._content_lines(slide_json.content)
            )
            return

        cols = 3
        card_w = Inches(3.78)
        card_h = Inches(1.28)
        start_x = self.MARGIN
        start_y = Inches(1.45)
        gap_x = Inches(0.28)
        gap_y = Inches(0.3)

        for idx, card in enumerate(cards[:9]):
            row = idx // cols
            col = idx % cols
            left = start_x + col * (card_w + gap_x)
            top = start_y + row * (card_h + gap_y)
            self._add_card(
                slide,
                left,
                top,
                card_w,
                card_h,
                card["title"],
                card["body"],
                card.get("image_search_query")
            )

    def render_comparison_table(
        self,
        slide_json,
        index
    ):

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        content = slide_json.content
        table_data = content.table_data

        if table_data is None:

            self._add_body_panel(
                slide,
                self._content_lines(content)
            )

            return

        if content.description:

            desc = slide.shapes.add_textbox(
                self.MARGIN,
                Inches(1.14),
                Inches(11.85),
                Inches(0.32)
            )
            p = desc.text_frame.paragraphs[0]
            p.text = content.description
            p.font.size = Pt(10.5)
            p.font.color.rgb = ThemeManager.DARK

        headers = table_data.headers[:5]
        rows = table_data.rows[:6]

        if not headers or not rows:

            self._add_body_panel(
                slide,
                ["Comparison table data was empty."]
            )

            return

        left = self.MARGIN
        top = Inches(1.58)
        width = Inches(11.85)
        height = Inches(4.95)
        col_count = len(headers)
        row_count = len(rows) + 1
        col_w = width / col_count
        row_h = height / row_count

        bg = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            left,
            top,
            width,
            height
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
        bg.line.color.rgb = ThemeManager.SECONDARY
        bg.line.width = Pt(1)

        for col, header in enumerate(headers):

            cell = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.RECTANGLE,
                left + col * col_w,
                top,
                col_w,
                row_h
            )
            cell.fill.solid()
            cell.fill.fore_color.rgb = ThemeManager.PRIMARY
            cell.line.color.rgb = ThemeManager.LIGHT
            self._set_cell_text(
                cell,
                str(header),
                ThemeManager.LIGHT,
                bold=True,
                size=10
            )

        for row_index, row in enumerate(rows):

            for col, header in enumerate(headers):

                value = (
                    row[col]
                    if col < len(row)
                    else ""
                )

                cell = slide.shapes.add_shape(
                    MSO_AUTO_SHAPE_TYPE.RECTANGLE,
                    left + col * col_w,
                    top + (row_index + 1) * row_h,
                    col_w,
                    row_h
                )
                cell.fill.solid()
                cell.fill.fore_color.rgb = (
                    RGBColor(255, 255, 255)
                    if row_index % 2 == 0
                    else RGBColor(240, 246, 252)
                )
                cell.line.color.rgb = RGBColor(220, 230, 240)
                self._set_cell_text(
                    cell,
                    str(value),
                    ThemeManager.DARK,
                    bold=col == 0,
                    size=9
                )

    def render_recommendations(
        self,
        slide_json,
        index
    ):

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        recommendations = slide_json.content.recommendations or []

        if not recommendations:
            self._add_body_panel(
                slide,
                self._content_lines(slide_json.content)
            )
            return

        for idx, item in enumerate(recommendations[:4]):
            top = Inches(1.35 + idx * 1.25)
            self._add_recommendation_card(
                slide,
                self.MARGIN,
                top,
                Inches(11.85),
                Inches(0.95),
                item.priority,
                item.title,
                item.description or "",
                item.business_impact or ""
            )

    def render_timeline(
        self,
        slide_json,
        index
    ):

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        milestones = slide_json.content.milestones or []
        if not milestones:
            self._add_body_panel(
                slide,
                self._content_lines(slide_json.content)
            )
            return

        line = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.RECTANGLE,
            Inches(1.0),
            Inches(3.72),
            Inches(11.0),
            Inches(0.05)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = ThemeManager.SECONDARY
        line.line.fill.background()

        count = min(len(milestones), 5)
        step = 10.7 / max(count - 1, 1)

        for idx, item in enumerate(milestones[:5]):
            left = Inches(0.75 + idx * step)
            dot = slide.shapes.add_shape(
                MSO_AUTO_SHAPE_TYPE.OVAL,
                left,
                Inches(3.55),
                Inches(0.35),
                Inches(0.35)
            )
            dot.fill.solid()
            dot.fill.fore_color.rgb = ThemeManager.ACCENT
            dot.line.fill.background()

            box = slide.shapes.add_textbox(
                left - Inches(0.25),
                Inches(4.05),
                Inches(2.0),
                Inches(1.35)
            )
            tf = box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = item.date
            p.font.bold = True
            p.font.size = Pt(10)
            p.font.color.rgb = ThemeManager.PRIMARY
            p2 = tf.add_paragraph()
            p2.text = item.title
            p2.font.size = Pt(11)
            p2.font.color.rgb = ThemeManager.DARK

    def render_chart_slide(
        self,
        slide_json,
        index
    ):

        if slide_json.content.chart_data is None:
            self.render_text_slide(slide_json, index)
            return

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        ChartRenderer.render_bar_chart(
            slide,
            slide_json.content.chart_data.model_dump()
        )

    def render_kpi_slide(
        self,
        slide_json,
        index
    ):

        slide = self.add_styled_slide(
            self._content_title(slide_json),
            index
        )

        kpis = slide_json.content.kpis or []
        if not kpis:
            self._add_body_panel(
                slide,
                self._content_lines(slide_json.content)
            )
            return

        cols = min(len(kpis), 4)
        card_w = Inches(2.72)
        start_x = self.MARGIN

        for idx, kpi in enumerate(kpis[:4]):
            left = start_x + idx * Inches(3.02)
            self._add_kpi_card(
                slide,
                left,
                Inches(2.35),
                card_w,
                Inches(1.65),
                kpi.value,
                kpi.label
            )

    def render_closing(
        self,
        slide_json,
        deck
    ):

        slide = self.prs.slides.add_slide(
            self.prs.slide_layouts[6]
        )
        bg = slide.background.fill
        bg.solid()
        bg.fore_color.rgb = ThemeManager.DARK

        box = slide.shapes.add_textbox(
            Inches(1.0),
            Inches(2.75),
            Inches(10.8),
            Inches(1.0)
        )
        p = box.text_frame.paragraphs[0]
        p.text = self._content_title(slide_json)
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = ThemeManager.LIGHT

        sub = slide.shapes.add_textbox(
            Inches(1.04),
            Inches(3.75),
            Inches(8.8),
            Inches(0.5)
        )
        sp = sub.text_frame.paragraphs[0]
        sp.text = deck.deck_metadata.presentation_title
        sp.font.size = Pt(16)
        sp.font.color.rgb = ThemeManager.ACCENT

    def _add_card(
        self,
        slide,
        left,
        top,
        width,
        height,
        title,
        body,
        image_query=None
    ):

        shape = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            left,
            top,
            width,
            height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = ThemeManager.LIGHT
        shape.line.color.rgb = ThemeManager.SECONDARY
        shape.line.width = Pt(1)

        text_left = Inches(0.18)

        if image_query:

            try:

                image_path = self.image_service.get_image(
                    image_query
                )

                slide.shapes.add_picture(
                    image_path,
                    left,
                    top,
                    Inches(1.08),
                    height
                )

                text_left = Inches(1.22)

            except Exception:

                text_left = Inches(0.18)

        tf = shape.text_frame
        tf.margin_left = text_left
        tf.margin_right = Inches(0.14)
        tf.margin_top = Inches(0.12)
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = title
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = ThemeManager.PRIMARY

        p2 = tf.add_paragraph()
        p2.text = body or ""
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = ThemeManager.DARK
        p2.space_before = Pt(3)

    def _add_recommendation_card(
        self,
        slide,
        left,
        top,
        width,
        height,
        priority,
        title,
        description,
        impact
    ):

        shape = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            left,
            top,
            width,
            height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        shape.line.color.rgb = ThemeManager.SECONDARY
        shape.line.width = Pt(1)

        badge = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            left + Inches(0.22),
            top + Inches(0.22),
            Inches(1.08),
            Inches(0.42)
        )
        badge.fill.solid()
        badge.fill.fore_color.rgb = ThemeManager.ACCENT
        badge.line.fill.background()
        self._set_cell_text(
            badge,
            priority or "Medium",
            ThemeManager.DARK,
            bold=True,
            size=8.5
        )

        tf = shape.text_frame
        tf.margin_left = Inches(1.52)
        tf.margin_right = Inches(0.18)
        tf.margin_top = Inches(0.1)
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = title
        p.font.bold = True
        p.font.size = Pt(12.5)
        p.font.color.rgb = ThemeManager.PRIMARY

        p2 = tf.add_paragraph()
        p2.text = description
        p2.font.size = Pt(8.8)
        p2.font.color.rgb = ThemeManager.DARK

        if impact:

            p3 = tf.add_paragraph()
            p3.text = f"Impact: {impact}"
            p3.font.size = Pt(8.8)
            p3.font.bold = True
            p3.font.color.rgb = ThemeManager.SECONDARY

    def _add_kpi_card(
        self,
        slide,
        left,
        top,
        width,
        height,
        value,
        label
    ):

        shape = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            left,
            top,
            width,
            height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = ThemeManager.PRIMARY
        shape.line.fill.background()

        tf = shape.text_frame
        tf.margin_left = Inches(0.18)
        tf.margin_top = Inches(0.18)

        p = tf.paragraphs[0]
        p.text = str(value)
        p.font.size = Pt(25)
        p.font.bold = True
        p.font.color.rgb = ThemeManager.LIGHT

        p2 = tf.add_paragraph()
        p2.text = label
        p2.font.size = Pt(10)
        p2.font.color.rgb = ThemeManager.ACCENT

    def _add_body_panel(
        self,
        slide,
        lines
    ):

        panel = slide.shapes.add_shape(
            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
            self.MARGIN,
            Inches(1.45),
            Inches(11.85),
            Inches(5.2)
        )
        panel.fill.solid()
        panel.fill.fore_color.rgb = ThemeManager.LIGHT
        panel.line.color.rgb = ThemeManager.SECONDARY
        panel.line.width = Pt(1)

        tf = panel.text_frame
        tf.margin_left = Inches(0.32)
        tf.margin_right = Inches(0.32)
        tf.margin_top = Inches(0.28)
        tf.word_wrap = True
        tf.clear()

        for line in (lines or [])[:12]:
            p = tf.add_paragraph()
            p.text = str(line).lstrip("- ")
            ThemeManager.style_body(p)
            p.space_after = Pt(8)

    def _cards(self, content):

        if content.insight_cards:
            return [
                {
                    "title": card.title,
                    "body": card.description,
                    "image_search_query": card.image_search_query
                }
                for card in content.insight_cards
            ]

        lines = self._content_lines(content)
        return [
            {
                "title": line.split(":", 1)[0][:42],
                "body": (
                    line.split(":", 1)[1].strip()
                    if ":" in line
                    else line
                ),
                "image_search_query": None
            }
            for line in lines
        ]

    def _set_cell_text(
        self,
        shape,
        text,
        color,
        bold=False,
        size=9
    ):

        tf = shape.text_frame
        tf.clear()
        tf.word_wrap = True
        tf.margin_left = Inches(0.08)
        tf.margin_right = Inches(0.08)
        tf.margin_top = Inches(0.05)
        tf.margin_bottom = Inches(0.03)
        p = tf.paragraphs[0]
        p.text = text
        p.font.color.rgb = color
        p.font.bold = bold
        p.font.size = Pt(size)
        p.alignment = PP_ALIGN.CENTER

    def _content_title(
        self,
        slide_json
    ):

        return (
            slide_json.content.title
            or slide_json.slide_type.replace(
                "_",
                " "
            ).title()
        )

    def _content_lines(
        self,
        content
    ):

        lines = []

        if content.subtitle:
            lines.append(content.subtitle)

        if content.description:
            lines.append(content.description)

        if content.bullets:
            lines.extend(str(bullet) for bullet in content.bullets)

        if content.insight_cards:
            lines.extend(
                f"{card.title}: {card.description}"
                for card in content.insight_cards
            )

        if content.recommendations:
            lines.extend(
                (
                    f"{item.priority}: {item.title} - "
                    f"{item.business_impact or item.description or ''}"
                )
                for item in content.recommendations
            )

        if content.milestones:
            lines.extend(
                (
                    f"{item.date}: {item.title} - "
                    f"{item.description}"
                )
                for item in content.milestones
            )

        if content.kpis:
            lines.extend(
                f"{kpi.label}: {kpi.value}"
                for kpi in content.kpis
            )

        return lines

    def save(
        self,
        path
    ):

        self.prs.save(path)
