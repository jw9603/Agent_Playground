"""
메모리 시스템 통합 예제
===================================
이 파일은 memory.ipynb 노트북에 추가할 코드 예제들을 담고 있습니다.
세 가지 메모리 시스템을 이메일 Agent에 통합하는 방법을 보여줍니다.

사용 방법:
1. 이 파일의 코드를 memory.ipynb 노트북에 새로운 셀로 추가
2. 각 섹션별로 실행하여 메모리 시스템 테스트
"""

# ============================================================================
# 셀 1: 메모리 시스템 임포트 및 초기화
# ============================================================================
"""
### Memory Systems Integration

이제 세 가지 메모리 시스템을 통합합니다:
1. **Episodic Memory**: Few-shot 예시
2. **Procedural Memory**: 시스템 규칙 및 절차
3. **Semantic Memory**: 사용자 프로필 및 지식 컬렉션
"""

from episodic_memory import episodic_memory
from procedural_memory import procedural_memory
from semantic_memory import semantic_memory
from memory_tools import memory_tools

# 메모리 시스템 통계 출력
print("=== 메모리 시스템 초기화 완료 ===\n")

# Episodic Memory 통계
episodic_stats = episodic_memory.get_statistics()
print("📚 Episodic Memory (에피소드 메모리):")
print(f"  - 전체 예시: {episodic_stats['total_examples']}개")
print(f"  - 성공 사례: {episodic_stats['success_examples']}개")
print(f"  - 실패 사례: {episodic_stats['failure_examples']}개")
print(f"  - 분류별: {episodic_stats['by_classification']}")
print()

# Procedural Memory 통계
procedural_stats = procedural_memory.get_summary()
print("⚙️  Procedural Memory (절차 메모리):")
print(f"  - 기본 미팅 시간: {procedural_stats['meeting_rules_summary']['default_meeting_duration']}분")
print(f"  - 미팅 간 버퍼: {procedural_stats['meeting_rules_summary']['buffer_time']}분")
print(f"  - 하루 최대 미팅: {procedural_stats['meeting_rules_summary']['max_meetings_per_day']}개")
print(f"  - 응답 패턴 템플릿: {procedural_stats['total_response_patterns']}개")
print()

# Semantic Memory 통계
semantic_stats = semantic_memory.get_statistics()
print("🧠 Semantic Memory (의미 메모리):")
print(f"  - VIP 연락처: {semantic_stats['vip_contacts']}명")
print(f"  - 진행 중인 프로젝트: {semantic_stats['current_projects']}개")
print(f"  - 총 컬렉션 항목: {semantic_stats['total_collection_items']}개")
print(f"  - 컬렉션별: {semantic_stats['collection_stats']}")


# ============================================================================
# 셀 2: Episodic Memory를 Triage에 통합
# ============================================================================
"""
### Episodic Memory 통합: Few-shot Examples

Triage 라우터에 Few-shot 예시를 추가하여 분류 정확도를 향상시킵니다.
"""

# Few-shot 예시 생성 (모든 분류 타입)
few_shot_examples = episodic_memory.get_few_shot_examples(
    classification_type="all",
    max_examples=5
)

print("=== Few-shot Examples for Triage ===")
print(few_shot_examples)
print()

# Triage 시스템 프롬프트에 예시 통합
def triage_router_with_memory(state: State) -> Command[
    Literal["response_agent", "__end__"]
]:
    """
    메모리가 통합된 Triage Router

    Episodic Memory의 Few-shot 예시를 활용하여 더 정확한 분류를 수행합니다.
    """
    from prompts import triage_system_prompt, triage_user_prompt

    # 이메일 라우팅에 필요한 메타데이터 추출
    author = state['email_input']['author']
    to = state['email_input']['to']
    subject = state['email_input']['subject']
    email_thread = state['email_input']['email_thread']

    # Few-shot 예시 생성 (Episodic Memory 활용)
    examples = episodic_memory.get_few_shot_examples(
        classification_type="all",
        max_examples=3  # 3개 예시 사용
    )

    # 분류용 시스템/사용자 프롬프트 생성
    system_prompt = triage_system_prompt.format(
        full_name=profile["full_name"],
        name=profile["name"],
        user_profile_background=profile["user_profile_background"],
        triage_no=prompt_instructions["triage_rules"]["ignore"],
        triage_notify=prompt_instructions["triage_rules"]["notify"],
        triage_email=prompt_instructions["triage_rules"]["respond"],
        examples=examples  # ✨ Episodic Memory 통합!
    )
    user_prompt = triage_user_prompt.format(
        author=author,
        to=to,
        subject=subject,
        email_thread=email_thread
    )

    # 라우터 LLM을 호출해 이메일 분류 결과 획득
    result = llm_router.invoke(
        [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
    )

    # 분류 결과에 따라 다음 노드(goto)와 상태 업데이트를 결정
    if result.classification == "respond":
        print("📧 Classification: RESPOND - This email requires a response")
        goto = "response_agent"
        update = {
            "messages": [
                {
                    "role": "user",
                    "content": f"Respond to the email {state['email_input']}",
                }
            ]
        }
    elif result.classification == "ignore":
        print("🚫 Classification: IGNORE - This email can be safely ignored")
        update = None
        goto = END
    elif result.classification == "notify":
        print("🔔 Classification: NOTIFY - This email contains important information")
        update = None
        goto = END
    else:
        raise ValueError(f"Invalid classification: {result.classification}")

    return Command(goto=goto, update=update)


# ============================================================================
# 셀 3: Procedural Memory를 Agent Prompt에 통합
# ============================================================================
"""
### Procedural Memory 통합: System Instructions

Agent에게 미팅 규칙, 작성 스타일, 응답 패턴 등의 절차적 지식을 제공합니다.
"""

# Procedural Memory의 지침 가져오기
agent_instructions = procedural_memory.get_instructions()

print("=== Procedural Memory Instructions ===")
print(agent_instructions)
print()

# 개선된 create_prompt 함수 (Procedural Memory 통합)
def create_prompt_with_memory(state):
    """
    Procedural Memory가 통합된 프롬프트 생성 함수

    미팅 규칙, 이메일 작성 스타일 등의 절차적 지식을 시스템 프롬프트에 포함시킵니다.
    """
    from prompts import agent_system_prompt

    # Procedural Memory에서 지침 가져오기
    instructions = procedural_memory.get_instructions()

    return [
        {
            "role": "system",
            "content": agent_system_prompt.format(
                instructions=instructions,  # ✨ Procedural Memory 통합!
                **profile
            )
        }
    ] + state['messages']


# ============================================================================
# 셀 4: Semantic Memory를 Agent에 통합 (Memory Tools 추가)
# ============================================================================
"""
### Semantic Memory 통합: User Profile & Memory Tools

Agent가 사용자 프로필을 참조하고 메모리를 검색/저장할 수 있도록 도구를 추가합니다.
"""

from prompts import agent_system_prompt_memory

# Semantic Memory의 포맷된 프로필 가져오기
user_profile_string = semantic_memory.get_formatted_profile_string()

print("=== User Profile from Semantic Memory ===")
print(user_profile_string)
print()

# Memory Tools를 포함한 전체 도구 목록
all_tools_with_memory = [
    write_email,
    schedule_meeting,
    check_calendar_availability
] + memory_tools  # ✨ Memory Tools 추가!

# Semantic Memory가 통합된 프롬프트 생성 함수
def create_prompt_with_semantic_memory(state):
    """
    Semantic Memory가 통합된 프롬프트 생성 함수

    사용자 프로필과 메모리 도구를 활용할 수 있도록 프롬프트를 구성합니다.
    """
    # Procedural + Semantic Memory 통합
    instructions = procedural_memory.get_instructions()
    profile_string = semantic_memory.get_formatted_profile_string()

    return [
        {
            "role": "system",
            "content": agent_system_prompt_memory.format(
                full_name=profile["full_name"],
                name=profile["name"],
                instructions=instructions,  # Procedural Memory
                profile=profile_string  # Semantic Memory
            )
        }
    ] + state['messages']


# 메모리가 완전히 통합된 Agent 생성
agent_with_full_memory = create_react_agent(
    "openai:gpt-4o",
    tools=all_tools_with_memory,  # Memory Tools 포함
    prompt=create_prompt_with_semantic_memory  # Semantic Memory 통합
)

print("✅ Memory-Enhanced Agent 생성 완료!")
print(f"   - 기본 도구: {len([write_email, schedule_meeting, check_calendar_availability])}개")
print(f"   - Memory 도구: {len(memory_tools)}개")
print(f"   - 총 도구: {len(all_tools_with_memory)}개")


# ============================================================================
# 셀 5: 완전한 메모리 시스템이 통합된 Email Agent 구축
# ============================================================================
"""
### Complete Memory-Enhanced Email Agent

세 가지 메모리 시스템이 모두 통합된 완전한 이메일 Agent를 구축합니다.
"""

from langgraph.graph import StateGraph, START, END

# 새로운 Email Agent 생성 (메모리 완전 통합)
email_agent_with_memory = StateGraph(State)
email_agent_with_memory = email_agent_with_memory.add_node(triage_router_with_memory)
email_agent_with_memory = email_agent_with_memory.add_node("response_agent", agent_with_full_memory)
email_agent_with_memory = email_agent_with_memory.add_edge(START, "triage_router_with_memory")
email_agent_with_memory = email_agent_with_memory.compile()

print("✅ Memory-Enhanced Email Agent 구축 완료!")
print()
print("통합된 메모리 시스템:")
print("  1. 📚 Episodic Memory → Triage 단계에서 Few-shot 학습")
print("  2. ⚙️  Procedural Memory → Agent 지침 및 행동 규칙")
print("  3. 🧠 Semantic Memory → 사용자 프로필 및 지식 베이스")


# ============================================================================
# 셀 6: 메모리 시스템 테스트 - 기본 테스트
# ============================================================================
"""
### Test 1: 기본 이메일 처리 테스트

메모리 시스템이 잘 작동하는지 확인합니다.
"""

# 테스트 이메일 1: VIP 고객 요청
test_email_vip = {
    "author": "VIP Client <clients@vip-company.com>",
    "to": "Jiwon Jeong <jiwon.jeong@company.com>",
    "subject": "프로젝트 진행 상황 업데이트 요청",
    "email_thread": """
안녕하세요 Jiwon님,

현재 진행 중인 AI 챗봇 프로젝트의 최신 상황을 공유해 주실 수 있을까요?
특히 베타 테스트 일정에 대해 논의하고 싶습니다.

이번 주 중으로 미팅이 가능하신가요?

감사합니다.
VIP Client
    """
}

print("=== Test 1: VIP Client Email ===")
response = email_agent_with_memory.invoke({"email_input": test_email_vip})
print()

# 마지막 메시지 출력
if response.get('messages'):
    response['messages'][-1].pretty_print()


# ============================================================================
# 셀 7: 메모리 시스템 테스트 - Memory Tools 사용
# ============================================================================
"""
### Test 2: Memory Tools 활용 테스트

Agent가 메모리를 검색하고 활용하는지 확인합니다.
"""

# 테스트: 과거 상호작용 기억 테스트
test_memory_query = {
    "author": "team-lead@company.com",
    "to": "Jiwon Jeong <jiwon.jeong@company.com>",
    "subject": "지난번 API 문서 검토 건은 어떻게 되었나요?",
    "email_thread": """
안녕하세요 Jiwon,

지난번에 VIP 고객사에서 요청한 API 문서 검토 건은 어떻게 진행되고 있나요?
현재 상황을 공유해 주시면 감사하겠습니다.

팀장
    """
}

print("=== Test 2: Memory Recall Test ===")
print("Agent가 과거 이메일 기록(Semantic Memory)을 검색하여 답변할 수 있는지 테스트합니다.")
print()

response = email_agent_with_memory.invoke({"email_input": test_memory_query})

# 모든 메시지 출력하여 Agent가 메모리를 검색했는지 확인
for msg in response['messages']:
    msg.pretty_print()
    print("-" * 80)


# ============================================================================
# 셀 8: 메모리 시스템 동적 업데이트 테스트
# ============================================================================
"""
### Test 3: 메모리 동적 업데이트

새로운 정보를 메모리에 추가하고 활용하는 테스트입니다.
"""

# 새로운 이메일 상호작용 추가
new_interaction = {
    "from": "new-colleague@company.com",
    "subject": "LangGraph 스터디 그룹 초대",
    "summary": "사내 LangGraph 스터디 그룹 참여 제안",
    "action_items": ["스터디 참여 여부 결정", "다음 주 화요일 첫 미팅"],
    "keywords": ["LangGraph", "스터디", "학습"]
}

# Semantic Memory에 추가
semantic_memory.add_to_collection("email_interactions", new_interaction)

print("✅ 새로운 이메일 상호작용이 메모리에 저장되었습니다.")
print()

# 메모리 검색 테스트
print("=== LangGraph 관련 메모리 검색 ===")
from memory_tools import search_specific_memory
result = search_specific_memory.invoke({
    "category": "email_interactions",
    "query": "LangGraph",
    "max_results": 3
})
print(result)


# ============================================================================
# 셀 9: Episodic Memory 동적 학습 테스트
# ============================================================================
"""
### Test 4: Episodic Memory에 새로운 예시 추가

Agent가 실패한 케이스나 새로운 패턴을 학습할 수 있도록 예시를 추가합니다.
"""

# 새로운 성공 사례 추가
new_success_example = {
    "from": "security@company.com",
    "subject": "긴급: 보안 취약점 발견",
    "body": "중요한 보안 취약점이 발견되었습니다. 즉시 조치가 필요합니다."
}

episodic_memory.add_example(
    email=new_success_example,
    classification="respond",
    reasoning="보안 취약점은 긴급하게 대응해야 하는 중요한 이슈이므로 즉시 응답이 필요합니다.",
    is_success=True
)

print("✅ 새로운 성공 사례가 Episodic Memory에 추가되었습니다.")
print()

# 업데이트된 통계 확인
updated_stats = episodic_memory.get_statistics()
print("=== Updated Episodic Memory Statistics ===")
print(f"전체 예시: {updated_stats['total_examples']}개")
print(f"성공 사례: {updated_stats['success_examples']}개")
print(f"분류별: {updated_stats['by_classification']}")


# ============================================================================
# 셀 10: Procedural Memory 규칙 동적 업데이트
# ============================================================================
"""
### Test 5: Procedural Memory 규칙 업데이트

사용자의 선호도가 변경되면 절차적 규칙을 업데이트할 수 있습니다.
"""

# 미팅 규칙 업데이트 예시
print("=== 미팅 규칙 업데이트 ===")
print(f"현재 하루 최대 미팅 수: {procedural_memory.meeting_rules['auto_decline']['max_meetings_per_day']}")

# 규칙 업데이트
procedural_memory.update_rule(
    category="meeting_rules",
    key="auto_decline",
    value={
        "too_short_notice": 4,  # 4시간 이내 요청은 거절 (2→4로 변경)
        "max_meetings_per_day": 4,  # 하루 최대 4개로 감소 (6→4로 변경)
        "weekend_meetings": False
    }
)

print(f"업데이트 후 하루 최대 미팅 수: {procedural_memory.meeting_rules['auto_decline']['max_meetings_per_day']}")
print()

# Semantic Memory의 사용자 프로필도 동시 업데이트
semantic_memory.update_profile(
    section="meeting_preferences",
    key="max_meetings_per_day",
    value=4
)


# ============================================================================
# 셀 11: 전체 메모리 시스템 요약 및 시각화
# ============================================================================
"""
### Memory System Summary

세 가지 메모리 시스템의 현재 상태를 요약합니다.
"""

print("=" * 80)
print("                    MEMORY SYSTEM SUMMARY")
print("=" * 80)
print()

# 1. Episodic Memory
print("📚 EPISODIC MEMORY (에피소드 메모리)")
print("-" * 80)
episodic_stats = episodic_memory.get_statistics()
print(f"목적: Triage 단계에서 Few-shot 학습")
print(f"총 예시: {episodic_stats['total_examples']}개")
print(f"  - 성공 사례: {episodic_stats['success_examples']}개")
print(f"  - 실패 사례: {episodic_stats['failure_examples']}개")
print(f"분류별 분포:")
for classification, count in episodic_stats['by_classification'].items():
    print(f"  - {classification}: {count}개")
print()

# 2. Procedural Memory
print("⚙️  PROCEDURAL MEMORY (절차 메모리)")
print("-" * 80)
procedural_stats = procedural_memory.get_summary()
print(f"목적: Agent의 행동 규칙 및 절차 정의")
print(f"미팅 규칙:")
print(f"  - 기본 미팅 시간: {procedural_stats['meeting_rules_summary']['default_meeting_duration']}분")
print(f"  - 미팅 간 버퍼: {procedural_stats['meeting_rules_summary']['buffer_time']}분")
print(f"  - 하루 최대 미팅: {procedural_stats['meeting_rules_summary']['max_meetings_per_day']}개")
print(f"작성 스타일:")
print(f"  - 기본 톤: {procedural_stats['writing_style_summary']['default_tone']}")
print(f"  - 불릿 포인트 사용: {procedural_stats['writing_style_summary']['use_bullet_points']}")
print(f"응답 패턴 템플릿: {procedural_stats['total_response_patterns']}개")
print()

# 3. Semantic Memory
print("🧠 SEMANTIC MEMORY (의미 메모리)")
print("-" * 80)
semantic_stats = semantic_memory.get_statistics()
print(f"목적: 사용자 프로필 및 지식 베이스 관리")
print(f"프로필 섹션: {semantic_stats['profile_sections']}개")
print(f"VIP 연락처: {semantic_stats['vip_contacts']}명")
print(f"진행 중인 프로젝트: {semantic_stats['current_projects']}개")
print(f"컬렉션 통계:")
for category, count in semantic_stats['collection_stats'].items():
    print(f"  - {category}: {count}개")
print(f"총 컬렉션 항목: {semantic_stats['total_collection_items']}개")
print()

print("=" * 80)
print("✅ 모든 메모리 시스템이 정상적으로 작동 중입니다!")
print("=" * 80)
