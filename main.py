from agents.codex_agent import CodexAgent
from manager.manager import Manager

def main():
    agent = CodexAgent()

    manager = Manager(agent)

    result = manager.execute("로그인 기능 추가")

    print(result)

if __name__ == "__main__":
    main()