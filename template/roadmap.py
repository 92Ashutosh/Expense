"""
roadmap.py

Business roadmap renderer.
"""


class RoadmapSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[5]
        )

        phases = (
            slide_data.content.phases
        )

        y = 1

        for phase in phases:

            textbox = (
                slide.shapes.add_textbox(
                    1000000,
                    y * 1000000,
                    7000000,
                    800000
                )
            )

            textbox.text = (
                f"{phase.phase}\n"
                f"{phase.duration}"
            )

            y += 1

        return slide