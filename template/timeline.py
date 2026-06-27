"""
timeline.py

Horizontal timeline renderer.
"""

from pptx.enum.shapes import (
    MSO_AUTO_SHAPE_TYPE
)


class TimelineSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[5]
        )

        milestones = (
            slide_data.content.milestones
        )

        start_x = 1

        for item in milestones:

            shape = (
                slide.shapes.add_shape(
                    MSO_AUTO_SHAPE_TYPE.OVAL,
                    start_x * 1000000,
                    2500000,
                    300000,
                    300000
                )
            )

            shape.text = item.date

            start_x += 1.5

        return slide