"""
content_slide.py

Image + bullets layout.
"""

from pptx.util import Inches

from services.image_service import (
    ImageService
)


class ContentSlide:

    @staticmethod
    def render(
        prs,
        slide_data
    ):

        slide = prs.slides.add_slide(
            prs.slide_layouts[1]
        )

        slide.shapes.title.text = (
            slide_data.content.title
        )

        body = (
            slide.placeholders[1]
        )

        bullets = (
            slide_data.content.bullets
        )

        body.text = "\n".join(
            bullets
        )

        query = (
            slide_data.content
            .image_search_query
        )

        image_path = (
            ImageService()
            .get_image(query)
        )

        slide.shapes.add_picture(
            image_path,
            Inches(7),
            Inches(1),
            width=Inches(3)
        )

        return slide