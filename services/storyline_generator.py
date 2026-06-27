"""
Generate presentation storyline.
"""

import json

from models.storyline_model import Storyline

from services.openai_service import (
    OpenAIService
)


class StorylineGenerator:

    def __init__(self):

        self.ai = OpenAIService()

    def generate(
        self,
        topic: str
    ) -> Storyline:

        prompt = f"""
You are a McKinsey consultant.

Generate presentation storyline.

Topic:
{topic}

Return JSON:

{{
    "presentation_title":"",
    "objective":"",
    "key_message":"",
    "story_flow":[
        {{
            "slide_title":"",
            "key_message":"",
            "supporting_points":[]
        }}
    ]
}}
"""

        raw_json = (
            self.ai.generate_json(prompt)
        )

        data = json.loads(raw_json)

        return Storyline.model_validate(
            data
        )
