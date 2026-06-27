"""
component_renderer.py
"""

from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.util import Inches

from ppt.theme_manager import ThemeManager


class ComponentRenderer:

    @staticmethod
    def render_kpi_card(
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

        shape.fill.fore_color.rgb = (
            ThemeManager.LIGHT
        )

        text_frame = shape.text_frame

        text_frame.text = f"{value}\n{label}"

    @staticmethod
    def render_insight_card(
        slide,
        left,
        top,
        width,
        height,
        title,
        description
    ):

        shape = slide.shapes.add_shape(

            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,

            left,
            top,
            width,
            height
        )

        shape.text = (
            f"{title}\n\n"
            f"{description}"
        )

    @staticmethod
    def render_recommendation_card(
        slide,
        left,
        top,
        width,
        height,
        title,
        impact
    ):

        shape = slide.shapes.add_shape(

            MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,

            left,
            top,
            width,
            height
        )

        shape.text = (
            f"{title}\n\n"
            f"Impact:\n{impact}"
        )