from openai import OpenAI
from config import settings


class AIService:

    def __init__(self):
        self.client = OpenAI(
            api_key=settings.OPENROUTER_API_KEY,
            base_url=settings.OPENROUTER_BASE_URL
        )

    def generate(self, prompt):

        try:
            response = self.client.chat.completions.create(
                model=settings.AI_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            print("RAW RESPONSE:", response)

            if not response.choices:
                raise Exception(f"No choices returned.\nResponse: {response}")

            message = response.choices[0].message

            if message is None or message.content is None:
                raise Exception(f"Empty message returned.\nResponse: {response}")

            return message.content

        except Exception as e:
            print("AI Error:", e)
            raise