"""
title_slide.py

Responsible for rendering
cover/title slides only.
"""

from pptx.util import Inches

from ppt.theme_manager import ThemeManager
from assets.background_manager import BackgroundManager


class TitleSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[6]
        )

        background_path = (
            BackgroundManager
            .get_background("corporate")
        )

        slide.shapes.add_picture(
            background_path,
            0,
            0,
            prs.slide_width,
            prs.slide_height
        )

        title_box = slide.shapes.add_textbox(
            Inches(0.8),
            Inches(2),
            Inches(8),
            Inches(1)
        )

        title_box.text = (
            slide_data.content.title
        )

        subtitle_box = (
            slide.shapes.add_textbox(
                Inches(0.8),
                Inches(3),
                Inches(8),
                Inches(0.5)
            )
        )

        subtitle_box.text = (
            slide_data.content.subtitle
        )

        return slide