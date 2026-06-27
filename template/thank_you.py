"""
thank_you.py

Final closing slide.
"""

from pptx.util import Inches


class ThankYouSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[6]
        )

        textbox = (
            slide.shapes.add_textbox(
                Inches(2),
                Inches(2),
                Inches(5),
                Inches(1)
            )
        )

        textbox.text = (
            slide_data.content.title
        )

        subtitle = (
            slide.shapes.add_textbox(
                Inches(2),
                Inches(3),
                Inches(5),
                Inches(0.5)
            )
        )

        subtitle.text = (
            slide_data.content.subtitle
        )

        return slide