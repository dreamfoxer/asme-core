import os

from dotenv import load_dotenv
from google import genai

from agents.base_agent import BaseAgent

class GeminiAgent(BaseAgent):
    def __init__(self) -> None:
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY가 설정되지 않았습니다."
            )
        self.client = genai.Client(api_key=api_key)

    def run(self, task : str) -> dict:
        print(f"[GeminiAgent] 작업 시작: {task} ")

        interaction = self.client.interactions.create(
            model="gemini-3.5-flash",
            input= task,
        )

        return {
            "agent": self.__class__.__name__,
            "status": "success",
            "task": task,
            "result": interaction.output_text,
        }