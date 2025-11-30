# 📚 Email Agent Memory System

이메일 자동 처리 Agent에 **세 가지 메모리 시스템**을 통합한 구현입니다.

## 🎯 개요

인간의 기억 시스템을 모방하여 다음 세 가지 타입의 메모리를 구현했습니다:

1. **📚 Episodic Memory (에피소드 메모리)** - 과거 경험과 사례
2. **⚙️ Procedural Memory (절차 메모리)** - 작업 수행 방법과 규칙
3. **🧠 Semantic Memory (의미 메모리)** - 사실과 일반 지식

## 📁 파일 구조

```
memory/
├── memory.ipynb                      # 메인 노트북 (이메일 Agent)
├── prompts.py                        # 시스템 프롬프트 템플릿
│
├── episodic_memory.py               # Episodic Memory 구현
├── procedural_memory.py             # Procedural Memory 구현
├── semantic_memory.py               # Semantic Memory 구현
├── memory_tools.py                  # LangChain 메모리 도구
│
├── memory_integration_example.py    # 통합 예제 코드
└── MEMORY_SYSTEM_README.md          # 이 문서
```

## 🔍 각 메모리 시스템 상세 설명

### 1. 📚 Episodic Memory (에피소드 메모리)

**목적**: 과거의 구체적인 이메일 처리 사례를 저장하고 Few-shot 학습에 활용

**위치**: Triage 단계 (이메일 분류)

**구현 파일**: `episodic_memory.py`

**주요 기능**:
- ✅ 성공 사례 저장 (올바르게 분류된 이메일)
- ❌ 실패 사례 저장 (무시해야 할 이메일)
- 🎓 Few-shot 프롬프트 생성
- 📊 통계 및 분석

**사용 예시**:
```python
from episodic_memory import episodic_memory

# Few-shot 예시 가져오기
examples = episodic_memory.get_few_shot_examples(
    classification_type="respond",  # "respond", "ignore", "notify", "all"
    max_examples=3
)

# 새로운 예시 추가
episodic_memory.add_example(
    email={"from": "...", "subject": "...", "body": "..."},
    classification="respond",
    reasoning="긴급한 요청이므로 즉시 응답 필요",
    is_success=True
)

# 통계 확인
stats = episodic_memory.get_statistics()
print(stats)
# {
#   "total_examples": 7,
#   "success_examples": 4,
#   "failure_examples": 3,
#   "by_classification": {"respond": 2, "ignore": 3, "notify": 2}
# }
```

**통합 방법**:
```python
# Triage 시스템 프롬프트에 Few-shot 예시 추가
examples = episodic_memory.get_few_shot_examples(max_examples=3)

system_prompt = triage_system_prompt.format(
    full_name="Jiwon Jeong",
    name="Jiwon",
    examples=examples,  # ← Episodic Memory 통합
    ...
)
```

---

### 2. ⚙️ Procedural Memory (절차 메모리)

**목적**: 작업 수행 방법, 규칙, 선호도를 저장

**위치**: Agent의 시스템 프롬프트 (Instructions)

**구현 파일**: `procedural_memory.py`

**주요 기능**:
- 📅 **미팅 규칙**: 기본 시간, 버퍼 타임, 선호 시간대
- ✍️ **이메일 작성 스타일**: 톤, 형식, 인사말 패턴
- 📋 **응답 패턴**: 상황별 응답 템플릿
- 🗓️ **캘린더 규칙**: 일정 관리 규칙

**사용 예시**:
```python
from procedural_memory import procedural_memory

# Agent 지침 가져오기
instructions = procedural_memory.get_instructions()
# 또는 특정 컨텍스트만
meeting_instructions = procedural_memory.get_instructions(context="meeting")

# 응답 템플릿 사용
template = procedural_memory.get_response_template(
    response_type="meeting_request",
    sub_type="accept",
    requester="Alice",
    preferred_day="화요일",
    time_slot="10:00-11:00",
    duration=30,
    subject="API 검토 미팅",
    attendees="Alice, Bob",
    sender_name="Jiwon"
)

# 규칙 업데이트
procedural_memory.update_rule(
    category="meeting_rules",
    key="auto_decline",
    value={"max_meetings_per_day": 4}
)
```

**저장된 규칙 예시**:
```python
# 미팅 규칙
{
    "default_duration": {
        "quick_sync": 15,
        "regular_meeting": 30,
        "deep_dive": 60
    },
    "buffer_time": {
        "between_meetings": 15,
        "lunch_break": 60
    },
    "preferred_time_slots": {
        "morning": "10:00-12:00",
        "afternoon": "14:00-16:00"
    }
}

# 작성 스타일
{
    "tone": {
        "default": "professional_friendly",
        "vip_client": "formal_respectful",
        "team_member": "casual_collaborative"
    }
}
```

**통합 방법**:
```python
# Agent 프롬프트에 절차적 지침 추가
instructions = procedural_memory.get_instructions()

system_prompt = agent_system_prompt.format(
    instructions=instructions,  # ← Procedural Memory 통합
    ...
)
```

---

### 3. 🧠 Semantic Memory (의미 메모리)

**목적**: 사용자 프로필, 연락처, 과거 상호작용 등 사실적 정보 저장

**위치**: Memory Tools를 통해 Agent가 검색/저장

**구현 파일**: `semantic_memory.py`, `memory_tools.py`

**주요 기능**:
- 👤 **사용자 프로필**: 기본 정보, 선호도, VIP 연락처
- 📧 **이메일 상호작용 기록**: 과거 대화 내용
- 📝 **사실 정보**: 회사 정책, 팀 프로세스
- 👥 **연락처**: 상세 연락처 정보
- 📊 **프로젝트 & 작업**: 진행 중인 업무

**사용 예시**:
```python
from semantic_memory import semantic_memory

# 프로필 조회
profile = semantic_memory.get_profile()
meeting_prefs = semantic_memory.get_profile("meeting_preferences")

# 프로필 업데이트
semantic_memory.update_profile(
    section="meeting_preferences",
    key="max_meetings_per_day",
    value=4
)

# 컬렉션 검색
emails = semantic_memory.search_collection(
    category="email_interactions",
    query="API",  # 키워드 검색
    filters={"priority": "high"}  # 필터
)

# 컬렉션에 추가
semantic_memory.add_to_collection(
    category="email_interactions",
    data={
        "from": "alice@company.com",
        "subject": "프로젝트 업데이트",
        "summary": "Q4 프로젝트 진행 상황 공유",
        "keywords": ["프로젝트", "Q4"]
    }
)

# VIP 확인
vip_info = semantic_memory.get_vip_info("ceo@company.com")
is_priority, level = semantic_memory.is_priority_sender("ceo@company.com")

# 포맷된 프로필 문자열 (프롬프트용)
profile_string = semantic_memory.get_formatted_profile_string()
```

**Memory Tools (Agent가 사용)**:
```python
from memory_tools import memory_tools

# 도구 목록
# 1. search_memory - 메모리 검색
# 2. manage_memory - 메모리 추가/수정
# 3. search_specific_memory - 특정 카테고리 상세 검색

# Agent에 도구 추가
agent = create_react_agent(
    model="openai:gpt-4o",
    tools=[write_email, schedule_meeting, ...] + memory_tools
)
```

**통합 방법**:
```python
# Agent 프롬프트에 사용자 프로필 추가
profile_string = semantic_memory.get_formatted_profile_string()

system_prompt = agent_system_prompt_memory.format(
    profile=profile_string,  # ← Semantic Memory 통합
    ...
)

# Memory Tools를 Agent에 추가
all_tools = base_tools + memory_tools
agent = create_react_agent(model, tools=all_tools, prompt=...)
```

---

## 🚀 전체 시스템 통합 방법

### Step 1: 메모리 시스템 임포트

```python
from episodic_memory import episodic_memory
from procedural_memory import procedural_memory
from semantic_memory import semantic_memory
from memory_tools import memory_tools
```

### Step 2: Triage Router에 Episodic Memory 통합

```python
def triage_router_with_memory(state):
    # Few-shot 예시 가져오기
    examples = episodic_memory.get_few_shot_examples(max_examples=3)

    # 시스템 프롬프트에 통합
    system_prompt = triage_system_prompt.format(
        examples=examples,  # Episodic Memory
        ...
    )

    # LLM 호출 및 분류
    result = llm_router.invoke([...])
    return Command(goto=..., update=...)
```

### Step 3: Agent Prompt에 Procedural + Semantic Memory 통합

```python
def create_prompt_with_full_memory(state):
    # Procedural Memory: 지침
    instructions = procedural_memory.get_instructions()

    # Semantic Memory: 프로필
    profile = semantic_memory.get_formatted_profile_string()

    return [{
        "role": "system",
        "content": agent_system_prompt_memory.format(
            instructions=instructions,
            profile=profile,
            ...
        )
    }] + state['messages']
```

### Step 4: Memory Tools 추가

```python
# 전체 도구 목록
all_tools = [
    write_email,
    schedule_meeting,
    check_calendar_availability
] + memory_tools  # Memory Tools 추가

# Agent 생성
agent = create_react_agent(
    "openai:gpt-4o",
    tools=all_tools,
    prompt=create_prompt_with_full_memory
)
```

### Step 5: 완전한 Email Agent 구축

```python
# Email Agent Graph 생성
email_agent = StateGraph(State)
email_agent.add_node(triage_router_with_memory)
email_agent.add_node("response_agent", agent)
email_agent.add_edge(START, "triage_router_with_memory")
email_agent = email_agent.compile()

# 실행
response = email_agent.invoke({"email_input": test_email})
```

---

## 📊 시스템 아키텍처

```
┌─────────────────────────────────────────────────────────────┐
│                      Email Agent                             │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│   Episodic   │   │  Procedural  │   │   Semantic   │
│    Memory    │   │    Memory    │   │    Memory    │
└──────────────┘   └──────────────┘   └──────────────┘
        │                   │                   │
        │                   │                   │
┌───────┴─────────┐ ┌──────┴──────┐   ┌────────┴─────────┐
│  Few-shot       │ │  System     │   │  Memory Tools    │
│  Examples       │ │  Prompts    │   │  - search        │
│                 │ │  & Rules    │   │  - manage        │
│  → Triage       │ │             │   │  - retrieve      │
│    단계         │ │  → Agent    │   │                  │
│                 │ │    지침     │   │  → Agent가 직접  │
│                 │ │             │   │     사용         │
└─────────────────┘ └─────────────┘   └──────────────────┘
```

---

## 🧪 테스트 방법

### 기본 테스트

```python
# VIP 이메일 테스트
test_email = {
    "author": "CEO <ceo@company.com>",
    "to": "Jiwon <jiwon.jeong@company.com>",
    "subject": "긴급 미팅 요청",
    "email_thread": "내일 오전 미팅 가능한가요?"
}

response = email_agent.invoke({"email_input": test_email})
```

### Memory Tools 테스트

```python
# Agent가 과거 기록을 검색하는지 테스트
test_email = {
    "author": "team-lead@company.com",
    "subject": "지난번 API 검토 건은 어떻게 되었나요?",
    ...
}

# Agent가 search_memory 도구를 사용하여 과거 이메일을 검색할 것임
response = email_agent.invoke({"email_input": test_email})
```

### 동적 학습 테스트

```python
# 새로운 패턴 학습
episodic_memory.add_example(
    email={"from": "security@...", "subject": "긴급: 보안 알림", ...},
    classification="respond",
    reasoning="보안 이슈는 긴급 대응 필요",
    is_success=True
)

# 이후 비슷한 이메일은 더 정확하게 분류됨
```

---

## 📈 성능 개선 효과

### Before (메모리 시스템 없음)
- ❌ 하드코딩된 규칙만 사용
- ❌ 과거 경험 활용 불가
- ❌ 사용자 프로필 미반영
- ❌ 컨텍스트 부족

### After (메모리 시스템 통합)
- ✅ Few-shot 학습으로 분류 정확도 향상
- ✅ 절차적 규칙으로 일관된 동작
- ✅ 사용자 프로필 기반 개인화
- ✅ 과거 상호작용 기억 및 활용

---

## 🔧 확장 가능성

### 1. Vector DB 통합
현재는 딕셔너리로 메모리를 관리하지만, 실제 서비스에서는:
- **Episodic Memory**: ChromaDB, Pinecone
- **Semantic Memory**: PostgreSQL + pgvector

### 2. 장기 메모리 저장
- SQLite, PostgreSQL 등으로 영구 저장
- 세션 간 메모리 공유

### 3. 메모리 우선순위 및 망각
- 중요도가 낮은 기억은 자동 삭제
- LRU (Least Recently Used) 정책

### 4. 멀티 유저 지원
```python
# 사용자별 메모리 인스턴스
jiwon_memory = create_semantic_memory("Jiwon")
alice_memory = create_semantic_memory("Alice")
```

---

## 📚 참고 자료

### 인간 메모리 시스템
- **Episodic Memory**: 개인적 경험과 사건
- **Procedural Memory**: 기술과 습관
- **Semantic Memory**: 사실과 개념

### LangChain/LangGraph 메모리
- [LangGraph Memory Documentation](https://langchain-ai.github.io/langgraph/concepts/memory/)
- [LangChain Memory Types](https://python.langchain.com/docs/modules/memory/)

---

## ✅ 체크리스트

메모리 시스템 구현 완료:
- [x] Episodic Memory 구현
- [x] Procedural Memory 구현
- [x] Semantic Memory 구현
- [x] Memory Tools 구현
- [x] Triage에 Episodic Memory 통합
- [x] Agent에 Procedural Memory 통합
- [x] Agent에 Semantic Memory 통합
- [x] 통합 테스트 예제 작성
- [x] 문서화

---

## 🎓 학습 포인트

1. **메모리의 중요성**: Agent는 과거 경험을 학습하고 활용할 수 있어야 함
2. **메모리 타입별 역할**: 각 메모리는 고유한 목적과 사용 시점이 있음
3. **동적 학습**: 새로운 경험을 지속적으로 학습하여 성능 향상
4. **개인화**: 사용자별 프로필과 선호도 반영

---


