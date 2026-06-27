"""
layout_engine.py

Maps slide type
to rendering template.
"""


class LayoutEngine:

    LAYOUT_MAP = {

        "title": "hero",

        "executive_summary": "cards",

        "content_with_image": "split",

        "comparison_table": "table",

        "card_grid": "grid",

        "chart": "chart",

        "timeline": "timeline",

        "swot": "swot",

        "kpi_dashboard": "kpi",

        "recommendation": "recommendation",

        "roadmap": "roadmap",

        "thank_you": "closing"
    }

    @classmethod
    def get_layout(
        cls,
        slide_type: str
    ):

        return cls.LAYOUT_MAP.get(
            slide_type,
            "default"
        )