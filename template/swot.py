"""
swot.py

2x2 SWOT matrix.
"""

from pptx.enum.shapes import (
    MSO_AUTO_SHAPE_TYPE
)


class SWOTSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[5]
        )

        quadrants = [

            ("Strengths",
             slide_data.content.strengths),

            ("Weaknesses",
             slide_data.content.weaknesses),

            ("Opportunities",
             slide_data.content.opportunities),

            ("Threats",
             slide_data.content.threats)
        ]

        positions = [

            (0.5, 1),

            (5, 1),

            (0.5, 3),

            (5, 3)
        ]

        for idx, (
            title,
            content
        ) in enumerate(
            quadrants
        ):

            x, y = positions[idx]

            box = (
                slide.shapes.add_textbox(
                    x * 1000000,
                    y * 1000000,
                    3500000,
                    1500000
                )
            )

            box.text = (
                f"{title}\n"
                + "\n".join(content)
            )

        return slide