"""
slide_generator.py

Storyline
    ↓
Deck JSON
"""

import json
from datetime import date

from models.deck_model import Deck

from models.storyline_model import (
    Storyline
)

from services.openai_service import (
    OpenAIService
)


class SlideGenerator:

    def __init__(self):

        self.ai = OpenAIService()

    def generate(
        self,
        storyline: Storyline
    ) -> Deck:

        prompt = f"""
You are an expert presentation designer.

Generate PPT deck.

Requirements:

- Use executive style
- Use consulting style
- 5 to 6 slides
- Mix slide types
- For every content_with_image slide, include content.image_search_query.
- For every card_grid insight card, include image_search_query for a relevant visual.
- For comparison_table slides, use 3 to 5 headers and 3 to 6 concise rows.
- For recommendation slides, include priority, description, and business_impact.

Available slide types:

title
executive_summary
content_with_image
comparison_table
card_grid
chart
timeline
swot
kpi_dashboard
recommendation
roadmap
thank_you

Storyline:

{storyline.model_dump_json(indent=2)}

Return valid JSON.

Required JSON shape:

{{
    "deck_metadata": {{
        "presentation_title": "",
        "subtitle": "",
        "audience": "",
        "industry": "",
        "author": "",
        "date": "",
        "theme": {{
            "name": "",
            "primary_color": "",
            "secondary_color": "",
            "accent_color": "",
            "font_family": ""
        }}
    }},
    "executive_summary": {{
        "key_message": "",
        "top_insights": []
    }},
    "slides": [
        {{
            "slide_type": "title",
            "content": {{
                "title": "",
                "subtitle": "",
                "description": "",
                "bullets": []
            }}
        }},
        {{
            "slide_type": "content_with_image",
            "content": {{
                "title": "",
                "description": "",
                "bullets": [],
                "image_search_query": ""
            }}
        }},
        {{
            "slide_type": "comparison_table",
            "content": {{
                "title": "",
                "description": "",
                "table_data": {{
                    "headers": [],
                    "rows": []
                }}
            }}
        }},
        {{
            "slide_type": "card_grid",
            "content": {{
                "title": "",
                "insight_cards": [
                    {{
                        "title": "",
                        "description": "",
                        "image_search_query": ""
                    }}
                ]
            }}
        }},
        {{
            "slide_type": "recommendation",
            "content": {{
                "title": "",
                "recommendations": [
                    {{
                        "title": "",
                        "description": "",
                        "business_impact": "",
                        "priority": ""
                    }}
                ]
            }}
        }}
    ]
}}
"""

        raw_json = (
            self.ai.generate_json(prompt)
        )

        data = self.normalize_deck_data(
            json.loads(raw_json),
            storyline
        )

        return Deck.model_validate(
            data
        )

    def normalize_deck_data(
        self,
        data: dict,
        storyline: Storyline
    ) -> dict:

        if not isinstance(data, dict):

            raise ValueError(
                "Deck response must be a JSON object."
            )

        slides = data.get("slides") or []

        data["deck_metadata"] = data.get(
            "deck_metadata"
        ) or self.default_metadata(
            data,
            storyline
        )

        data["executive_summary"] = data.get(
            "executive_summary"
        ) or self.default_executive_summary(
            data,
            storyline,
            slides
        )

        data["slides"] = [
            self.normalize_slide(slide)
            for slide in slides
        ]

        return data

    def default_metadata(
        self,
        data: dict,
        storyline: Storyline
    ) -> dict:

        return {
            "presentation_title": (
                data.get("presentation_title")
                or storyline.presentation_title
            ),
            "subtitle": data.get(
                "subtitle",
                storyline.objective
            ),
            "audience": data.get(
                "audience",
                "Executive leadership"
            ),
            "industry": data.get(
                "industry",
                "General"
            ),
            "author": data.get(
                "author",
                "AI Executive PPT Generator"
            ),
            "date": data.get(
                "date",
                date.today().isoformat()
            ),
            "theme": data.get(
                "theme"
            ) or {
                "name": "Executive",
                "primary_color": "#0F4C81",
                "secondary_color": "#2D7FF9",
                "accent_color": "#FFB000",
                "font_family": "Aptos"
            }
        }

    def default_executive_summary(
        self,
        data: dict,
        storyline: Storyline,
        slides: list
    ) -> dict:

        top_insights = data.get(
            "top_insights"
        )

        if not top_insights:

            top_insights = [
                item.key_message or item.slide_title
                for item in storyline.story_flow[:3]
            ]

        if not top_insights and slides:

            top_insights = [
                slide.get("title", "")
                for slide in slides[:3]
                if isinstance(slide, dict)
                and slide.get("title")
            ]

        return {
            "key_message": data.get(
                "key_message",
                storyline.key_message
            ),
            "top_insights": top_insights or [
                storyline.key_message
            ]
        }

    def normalize_slide(
        self,
        slide: dict
    ) -> dict:

        if not isinstance(slide, dict):

            raise ValueError(
                "Each slide must be a JSON object."
            )

        if (
            "slide_type" in slide
            and "content" in slide
        ):

            return slide

        content_keys = {
            "title",
            "subtitle",
            "description",
            "bullets",
            "image_search_query",
            "insight_cards",
            "kpis",
            "recommendations",
            "milestones",
            "chart_data",
            "table_data"
        }

        content = {
            key: value
            for key, value in slide.items()
            if key in content_keys
        }

        content = self.normalize_content_aliases(
            content,
            slide
        )

        return {
            "slide_type": slide.get(
                "slide_type",
                slide.get("type", "content")
            ),
            "content": content
        }

    def normalize_content_aliases(
        self,
        content: dict,
        slide: dict
    ) -> dict:

        if "image_query" in slide:

            content["image_search_query"] = slide[
                "image_query"
            ]

        if "cards" in slide:

            content["insight_cards"] = slide["cards"]

        if "insights" in slide:

            content["insight_cards"] = slide[
                "insights"
            ]

        if "items" in slide:

            slide_type = slide.get(
                "type",
                slide.get("slide_type", "")
            )

            if slide_type == "recommendation":

                content["recommendations"] = [
                    self.normalize_recommendation(
                        item
                    )
                    for item in slide["items"]
                ]

            else:

                content.setdefault(
                    "bullets",
                    slide["items"]
                )

        if "timeline" in slide:

            content["milestones"] = slide[
                "timeline"
            ]

        if "table" in slide:

            content["table_data"] = slide["table"]

        if "comparison" in slide:

            content["table_data"] = slide["comparison"]

        return content

    def normalize_recommendation(
        self,
        item
    ):

        if not isinstance(item, dict):

            return {
                "title": str(item),
                "description": "",
                "business_impact": ""
            }

        normalized = dict(item)

        if "business_impact" not in normalized:

            normalized["business_impact"] = (
                normalized.get("impact")
                or normalized.get("benefit")
                or normalized.get("outcome")
                or ""
            )

        if "description" not in normalized:

            normalized["description"] = (
                normalized.get("rationale")
                or normalized.get("details")
                or normalized.get("business_impact")
                or ""
            )

        normalized.setdefault(
            "priority",
            "Medium"
        )

        normalized.setdefault(
            "title",
            normalized.get("name", "Recommendation")
        )

        return normalized
