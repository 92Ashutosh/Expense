from openai import OpenAI
import os


class OpenAIService:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv(
                "OPENAI_API_KEY"
            )
        )

    def generate_json(
        self,
        prompt: str
    ) -> str:

        response = (
            self.client.chat.completions.create(
                model="gpt-5",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                response_format={
                    "type": "json_object"
                }
            )
        )

        return (
            response
            .choices[0]
            .message
            .content
        )