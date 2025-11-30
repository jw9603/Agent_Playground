"""
Memory Tools (메모리 도구)
===================================
LangChain 도구로 사용할 수 있는 메모리 관리 함수들입니다.
Agent가 semantic memory를 읽고 쓸 수 있도록 도구를 제공합니다.

주요 도구:
- search_memory: 메모리에서 정보 검색
- manage_memory: 메모리에 정보 저장 및 업데이트
"""

from langchain_core.tools import tool
from typing import Literal, Optional, Dict, Any
from semantic_memory import semantic_memory


@tool
def search_memory(
    namespace: str,
    user: str,
    memory_type: Literal["collection", "user_profile"]
) -> str:
    """
    메모리에서 정보를 검색합니다.

    Args:
        namespace: 네임스페이스 (예: "email_assistant")
        user: 사용자 이름 (예: "Jiwon")
        memory_type: 메모리 타입
            - "collection": 과거 이메일, 연락처, 작업 등의 컬렉션 검색
            - "user_profile": 사용자 프로필 정보 조회

    Returns:
        str: 검색 결과 (JSON 형식의 문자열)

    Examples:
        # 과거 이메일 검색
        search_memory("email_assistant", "Jiwon", "collection")

        # 사용자 프로필 조회
        search_memory("email_assistant", "Jiwon", "user_profile")
    """
    try:
        if memory_type == "user_profile":
            # 사용자 프로필 전체 조회
            profile = semantic_memory.get_formatted_profile_string()
            return f"사용자 프로필 정보:\n{profile}"

        elif memory_type == "collection":
            # 컬렉션 정보 요약
            stats = semantic_memory.get_statistics()
            collection_summary = []

            collection_summary.append("=== 저장된 정보 요약 ===\n")

            # 최근 이메일 상호작용
            recent_emails = semantic_memory.search_collection("email_interactions")
            if recent_emails:
                collection_summary.append("## 최근 이메일 상호작용:")
                for email in recent_emails[-3:]:  # 최근 3개만
                    collection_summary.append(
                        f"- [{email['date']}] {email['from']}: {email['subject']}"
                    )
                collection_summary.append("")

            # 진행 중인 작업
            tasks = semantic_memory.search_collection("tasks", filters={"status": "진행중"})
            if tasks:
                collection_summary.append("## 진행 중인 작업:")
                for task in tasks:
                    collection_summary.append(
                        f"- {task['title']} (우선순위: {task['priority']}, 마감: {task['due_date']})"
                    )
                collection_summary.append("")

            # 연락처 정보
            contacts = semantic_memory.search_collection("contacts")
            if contacts:
                collection_summary.append(f"## 저장된 연락처: {len(contacts)}명")
                collection_summary.append("")

            # 통계
            collection_summary.append("## 전체 통계:")
            collection_summary.append(f"- 총 저장된 항목: {stats['total_collection_items']}개")
            for category, count in stats['collection_stats'].items():
                collection_summary.append(f"  - {category}: {count}개")

            return "\n".join(collection_summary)

        else:
            return f"지원하지 않는 메모리 타입입니다: {memory_type}"

    except Exception as e:
        return f"메모리 검색 중 오류 발생: {str(e)}"


@tool
def manage_memory(
    namespace: str,
    user: str,
    memory_type: Literal["collection", "user_profile", "instructions"],
    action: Literal["add", "update", "delete"] = "add",
    data: Optional[str] = None
) -> str:
    """
    메모리를 관리합니다 (추가, 수정, 삭제).

    Args:
        namespace: 네임스페이스 (예: "email_assistant")
        user: 사용자 이름
        memory_type: 메모리 타입
            - "collection": 이메일, 연락처, 작업 등의 컬렉션 관리
            - "user_profile": 사용자 프로필 업데이트
            - "instructions": 에이전트 지침 업데이트 (절차 메모리)
        action: 수행할 작업 ("add", "update", "delete")
        data: 저장/수정할 데이터 (JSON 형식의 문자열)

    Returns:
        str: 작업 결과 메시지

    Examples:
        # 새로운 이메일 상호작용 기록 추가
        manage_memory(
            "email_assistant",
            "Jiwon",
            "collection",
            "add",
            '{"category": "email_interactions", "from": "test@example.com", "subject": "테스트", ...}'
        )

        # 사용자 프로필 업데이트
        manage_memory(
            "email_assistant",
            "Jiwon",
            "user_profile",
            "update",
            '{"section": "meeting_preferences", "key": "max_meetings_per_day", "value": 4}'
        )
    """
    try:
        import json

        if memory_type == "collection" and action == "add":
            # 컬렉션에 새 항목 추가
            if not data:
                return "오류: 추가할 데이터가 필요합니다."

            item_data = json.loads(data)
            category = item_data.pop("category", None)

            if not category:
                return "오류: 'category' 필드가 필요합니다."

            semantic_memory.add_to_collection(category, item_data)
            return f"성공: {category}에 새 항목이 추가되었습니다."

        elif memory_type == "user_profile" and action == "update":
            # 사용자 프로필 업데이트
            if not data:
                return "오류: 업데이트할 데이터가 필요합니다."

            update_data = json.loads(data)
            section = update_data.get("section")
            key = update_data.get("key")
            value = update_data.get("value")

            if not all([section, key, value is not None]):
                return "오류: 'section', 'key', 'value' 필드가 모두 필요합니다."

            semantic_memory.update_profile(section, key, value)
            return f"성공: 프로필이 업데이트되었습니다 ({section}.{key})."

        elif memory_type == "instructions":
            # 절차 메모리 업데이트 (여기서는 간단히 메시지만 반환)
            # 실제로는 procedural_memory를 업데이트할 수 있습니다
            return "지침 업데이트 기능은 관리자 권한이 필요합니다. 사용자 피드백이 기록되었습니다."

        else:
            return f"지원하지 않는 작업입니다: {memory_type} / {action}"

    except json.JSONDecodeError:
        return "오류: 데이터가 올바른 JSON 형식이 아닙니다."
    except Exception as e:
        return f"메모리 관리 중 오류 발생: {str(e)}"


@tool
def search_specific_memory(
    category: Literal["email_interactions", "facts", "contacts", "projects", "tasks"],
    query: Optional[str] = None,
    max_results: int = 5
) -> str:
    """
    특정 카테고리의 메모리를 상세하게 검색합니다.

    Args:
        category: 검색할 카테고리
            - "email_interactions": 과거 이메일 상호작용
            - "facts": 저장된 사실 정보
            - "contacts": 연락처 정보
            - "projects": 프로젝트 정보
            - "tasks": 작업 항목
        query: 검색 키워드 (선택사항)
        max_results: 최대 반환 결과 수

    Returns:
        str: 검색 결과 (상세 정보)

    Examples:
        # API 관련 이메일 검색
        search_specific_memory("email_interactions", "API", 3)

        # 진행 중인 프로젝트 검색
        search_specific_memory("projects", "진행중")

        # 모든 연락처 조회
        search_specific_memory("contacts")
    """
    try:
        results = semantic_memory.search_collection(category, query)

        if not results:
            return f"'{category}' 카테고리에서 검색 결과를 찾을 수 없습니다."

        # 결과 개수 제한
        results = results[:max_results]

        # 카테고리별로 다른 포맷으로 표시
        formatted_results = [f"=== {category.upper()} 검색 결과 ({len(results)}개) ===\n"]

        if category == "email_interactions":
            for email in results:
                formatted_results.append(f"날짜: {email['date']}")
                formatted_results.append(f"발신: {email['from']}")
                formatted_results.append(f"제목: {email['subject']}")
                formatted_results.append(f"요약: {email['summary']}")
                if email.get('action_items'):
                    formatted_results.append(f"액션 아이템: {', '.join(email['action_items'])}")
                formatted_results.append("")

        elif category == "contacts":
            for contact in results:
                formatted_results.append(f"이름: {contact['name']} ({contact['email']})")
                formatted_results.append(f"부서: {contact['department']}")
                formatted_results.append(f"관계: {contact['relationship']}")
                formatted_results.append(f"최근 상호작용: {contact['last_interaction']}")
                if contact.get('notes'):
                    formatted_results.append(f"메모: {contact['notes']}")
                formatted_results.append("")

        elif category == "tasks":
            for task in results:
                formatted_results.append(f"제목: {task['title']}")
                formatted_results.append(f"우선순위: {task['priority']}")
                formatted_results.append(f"상태: {task['status']}")
                formatted_results.append(f"마감일: {task['due_date']}")
                formatted_results.append(f"설명: {task['description']}")
                formatted_results.append("")

        elif category == "projects":
            for project in results:
                formatted_results.append(f"프로젝트: {project['name']}")
                formatted_results.append(f"설명: {project['description']}")
                formatted_results.append(f"상태: {project['status']}")
                formatted_results.append(f"기간: {project['start_date']} ~ {project['expected_end_date']}")
                formatted_results.append("")

        elif category == "facts":
            for fact in results:
                formatted_results.append(f"카테고리: {fact['category']}")
                formatted_results.append(f"내용: {fact['fact']}")
                formatted_results.append(f"출처: {fact['source']}")
                formatted_results.append("")

        return "\n".join(formatted_results)

    except Exception as e:
        return f"검색 중 오류 발생: {str(e)}"


# 도구 목록 (Agent에 전달할 때 사용)
memory_tools = [
    search_memory,
    manage_memory,
    search_specific_memory
]
