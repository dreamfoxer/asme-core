from agents.base_agent import BaseAgent

class CodexAgent(BaseAgent):
    def run(self, task: str):
        print(f"[CodexAgent] 작업 시작: {task}")

        return {
            "status": "success",
            "task": task,
            "result": "Mock 결과"
        }