"""
executive_summary.py

Creates KPI cards and
headline summary.
"""

from ppt.component_renderer import (
    ComponentRenderer
)


class ExecutiveSummarySlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[5]
        )

        x = 0.5

        cards = (
            slide_data.content
            .insight_cards
        )

        for card in cards:

            ComponentRenderer.render_kpi_card(
                slide,
                left=x,
                top=1,
                width=2,
                height=1.2,
                value=card.value,
                label=card.title
            )

            x += 2.3

        return slide