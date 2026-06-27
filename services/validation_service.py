"""
validation_service.py

Validate deck before rendering.

This is the safety layer between GPT
and python-pptx.
"""

from models.deck_model import Deck


class ValidationService:

    ALLOWED_SLIDE_TYPES = {
        "title",
        "executive_summary",
        "content_with_image",
        "comparison_table",
        "card_grid",
        "chart",
        "timeline",
        "swot",
        "kpi_dashboard",
        "image_gallery",
        "quote",
        "recommendation",
        "roadmap",
        "thank_you"
    }

    @classmethod
    def validate_deck(
        cls,
        deck: Deck
    ) -> None:

        if not deck.slides:
            raise ValueError(
                "Deck contains no slides."
            )

        for slide in deck.slides:

            cls.validate_slide(slide)

    @classmethod
    def validate_slide(
        cls,
        slide
    ):

        if (
            slide.slide_type
            not in cls.ALLOWED_SLIDE_TYPES
        ):
            raise ValueError(
                f"Invalid slide type: "
                f"{slide.slide_type}"
            )

        if (
            slide.content is None
        ):
            raise ValueError(
                "Slide content missing"
            )