"""
theme_manager.py

All styling should come from here.

Never hardcode colors inside slides.
"""

from pptx.util import Pt
from pptx.dml.color import RGBColor


class ThemeManager:

    # Corporate theme colors
    PRIMARY = RGBColor(15, 76, 129)

    SECONDARY = RGBColor(45, 127, 249)

    ACCENT = RGBColor(255, 176, 0)

    DARK = RGBColor(30, 30, 30)

    LIGHT = RGBColor(245, 245, 245)

    # Font sizes
    TITLE_SIZE = Pt(28)

    SUBTITLE_SIZE = Pt(18)

    BODY_SIZE = Pt(14)

    KPI_SIZE = Pt(24)

    @classmethod
    def style_title(cls, paragraph):

        paragraph.font.size = cls.TITLE_SIZE

        paragraph.font.bold = True

        paragraph.font.color.rgb = cls.PRIMARY

    @classmethod
    def style_body(cls, paragraph):

        paragraph.font.size = cls.BODY_SIZE

        paragraph.font.color.rgb = cls.DARK

    @classmethod
    def style_kpi(cls, paragraph):

        paragraph.font.size = cls.KPI_SIZE

        paragraph.font.bold = True

        paragraph.font.color.rgb = cls.SECONDARY