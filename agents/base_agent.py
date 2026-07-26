from abc import ABC, abstractclassmethod

class BaseAgent(ABC):

    @abstractclassmethod
    def run(self, task: str):
        pass