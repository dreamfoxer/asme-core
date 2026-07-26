class Manager:

    def __init__(self, agent):
        self.agent = agent

    def execute(self, task : str):
        print("[Manager] 작업을 Agent에게 전달합니다.")

        result = self.agent.run(task)

        return result