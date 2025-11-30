# Agent

이 디렉토리에서는 LangGraph 프레임워크를 활용하여 Agent에 대한 학습을 진행합니다.

## 학습 목표

- LangGraph 프레임워크의 핵심 개념 이해
- Agent의 동작 원리 및 구현 방법 학습
- 다양한 Agent 패턴 실습
- 실전 프로젝트에 적용 가능한 Agent 개발 능력 배양

## 주요 내용

### 1. LangGraph 기초
- LangGraph의 핵심 구성 요소 (Nodes, Edges, State)
- Graph 구조 설계 및 실행 흐름 이해

### 2. Agent 개발
- ReAct Agent 패턴
- Tool 활용 및 통합
- Memory와 State 관리
- Multi-Agent 시스템
- 등등...

### 3. 실습 프로젝트
- 실제 사용 사례를 통한 Agent 구현
- 성능 최적화 및 디버깅

## 시작하기

### 환경 설정

1. `.env` 파일 생성:
   ```bash
   # .env.example 파일을 복사하여 .env 파일 생성
   cp .env.example .env
   ```

   생성된 `.env` 파일을 열어 실제 API 키 값으로 변경:
   - `OPENAI_API_KEY`: OpenAI API 키
   - `LANGSMITH_API_KEY`: LangSmith API 키 (선택사항)
   - `ANTHROPIC_API_KEY`: Anthropic API 키 (선택사항)
   - `TAVILY_API_KEY`: Tavily Search API 키 (Agent 도구 사용 시 필요)
   - 기타 필요한 API 키들

2. 필요한 패키지 설치:
   ```bash
   poetry install
   ```

### 실행 방법

각 주제별 Jupyter Notebook을 순차적으로 실행하며 학습을 진행합니다.

## 참고 자료

- [LangGraph 공식 문서](https://langchain-ai.github.io/langgraph/)
- [LangChain 공식 문서](https://python.langchain.com/)
