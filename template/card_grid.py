"""
card_grid.py

Four card business layout.
"""

from ppt.component_renderer import (
    ComponentRenderer
)


class CardGridSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[5]
        )

        x = 0.3

        for card in (
            slide_data.content.cards
        ):

            ComponentRenderer.render_insight_card(
                slide,
                left=x,
                top=1.5,
                width=2.2,
                height=1.8,
                title=card.title,
                description=card.description
            )

            x += 2.3

        return slide