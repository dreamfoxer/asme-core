# AMSE (Autonomous Multi-Agent Software Engineer)

> AI 에이전트들이 협업하여 소프트웨어를 개발하고,
> 사용자의 피드백을 학습하여 점점 더 원하는 결과를 생성하는
> Multi-Agent Software Engineering Platform

---

# Project Vision

AMSE는 단순한 AI 코드 생성기가 아니다.

목표는 여러 AI Agent를 하나의 개발팀처럼 운영하는 것이다.

예시

```
                    Manager
                        │
        ┌───────────────┼───────────────┐
        │               │               │
 Frontend Agent   Backend Agent   Test Agent
        │               │               │
        └───────────────┼───────────────┘
                        │
                 Review Engine
                        │
                 User Smartphone
                    True / False
                        │
                Preference Engine
                        │
                Next Project Improve
```

---

# Ultimate Goal

AMSE는 다음과 같은 기능을 목표로 한다.

- Multi-Agent Architecture
- Parallel Task Execution
- Automatic Project Management
- Human Review System
- Preference Learning
- Continuous Improvement
- OpenAI API Integration
- Git Automation
- Project Memory

---

# Development Roadmap

## v0.1

- Development Environment
- Python Project
- Virtual Environment

Status

Completed

---

## v0.2

Implemented

- BaseAgent
- CodexAgent (Mock)
- Manager
- Manager → Agent Task Execution

Status

Completed

---

## v0.3

Goal

- Multiple Agents
- Manager manages multiple agents
- Sequential execution

Status

Planned

---

## v0.4

Goal

- asyncio
- Parallel execution

Status

Planned

---

## v0.5

Goal

- Review Engine
- Smartphone approval

Status

Planned

---

## v0.6

Goal

- Feedback Database
- Boolean Review Storage

Status

Planned

---

## v0.7

Goal

- Preference Engine
- Pattern Analysis
- Automatic Prompt Improvement

Status

Planned

---

## v0.8

Goal

- Git Automation

Status

Planned

---

## v1.0

Goal

- OpenAI API Integration
- Real AI Agents

Status

Future

---

# Current Architecture

```
AMSE
│
├── agents
│   ├── base_agent.py
│   └── codex_agent.py
│
├── manager
│   └── manager.py
│
├── projects
├── prompts
├── tests
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Design Principles

## 1. Interface First

Every Agent must inherit BaseAgent.

```
run(task)
```

---

## 2. Manager Never Knows Implementation

Manager only calls

```
agent.run(task)
```

Manager should never depend on a specific AI implementation.

---

## 3. Mock First

Before connecting OpenAI API,

MockAgent should simulate the system.

Reason:

- Faster development
- Easier testing
- Lower cost

---

## 4. Replace, Don't Rewrite

When OpenAI API is added,

Only replace

```
MockAgent

↓

OpenAIAgent
```

The Manager should not require modification.

---

# Long-Term Workflow

```
User Request

↓

Manager

↓

Multiple AI Agents

↓

Generated Results

↓

Smartphone Review

↓

True / False

↓

Preference Database

↓

Pattern Analysis

↓

Better Next Generation
```

---

# Technologies

Current

- Python
- Git
- GitHub
- VS Code

Future

- OpenAI API
- asyncio
- SQLite
- FastAPI
- Docker
- Redis
- Celery

---

# Current Status

Current Version

```
v0.2
```

Completed

- Python Environment
- Git Project
- BaseAgent
- Manager
- Mock CodexAgent

Next Goal

```
v0.3

Multiple Agents
```

---

# Rules

This project follows these rules.

1. Never rewrite from scratch.
2. Refactor existing code.
3. Commit after every completed feature.
4. One feature per commit.
5. Build architecture before connecting AI.

---

# Future Contributors

Any AI assistant contributing to this project should:

- Preserve the architecture.
- Avoid unnecessary rewrites.
- Extend existing components.
- Follow object-oriented design.
- Maintain backward compatibility whenever possible.
