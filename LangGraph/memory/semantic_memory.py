"""
Semantic Memory (의미 메모리)
===================================
일반적인 지식과 사실에 대한 정보를 저장하는 메모리 시스템입니다.
이메일 에이전트에서는 사용자 프로필, VIP 연락처, 과거 상호작용 등을 관리합니다.

주요 기능:
- User Profile: 사용자의 선호도, 우선순위, 개인 정보
- Collection: 연락처, 프로젝트 정보, 과거 대화 기록
- Search & Retrieval: 저장된 정보를 검색하고 활용
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
import json


class SemanticMemory:
    """
    의미 메모리 클래스

    사용자 프로필과 지식 컬렉션을 관리합니다.
    실제 서비스에서는 벡터 DB나 그래프 DB를 사용할 수 있습니다.
    """

    def __init__(self, user_name: str):
        """
        의미 메모리 초기화

        Args:
            user_name: 사용자 이름 (메모리의 주인)
        """
        self.user_name = user_name

        # 사용자 프로필 (User Profile)
        self.user_profile = self._initialize_user_profile()

        # 지식 컬렉션 (Knowledge Collection)
        # 실제로는 벡터 DB에 저장되지만, 여기서는 딕셔너리로 시뮬레이션
        self.collection = self._initialize_collection()

    def _initialize_user_profile(self) -> Dict:
        """
        사용자 프로필 초기화

        Returns:
            Dict: 사용자의 기본 프로필 정보
        """
        return {
            # 기본 정보
            "basic_info": {
                "full_name": "Jiwon Jeong",
                "name": "Jiwon",
                "title": "주니어 AI 연구원",
                "department": "AI Research Team",
                "company": "롯데이노베이트",
                "email": "jiwon.jeong@company.com",
                "timezone": "Asia/Seoul"
            },

            # 미팅 선호도
            "meeting_preferences": {
                "preferred_meeting_length": 30,  # 기본 30분
                "preferred_days": ["화요일", "수요일", "목요일"],  # 선호 요일
                "preferred_times": ["10:00-12:00", "14:00-16:00"],  # 선호 시간
                "avoid_times": ["12:00-13:00", "18:00-"],  # 피해야 할 시간
                "max_meetings_per_day": 5,  # 하루 최대 미팅 수
                "preferred_meeting_type": "virtual",  # 화상 선호
                "buffer_between_meetings": 15  # 미팅 간 버퍼 (분)
            },

            # 응답 우선순위 설정
            "response_priorities": {
                # 발신자 기반 우선순위 (1=최고, 5=최저)
                "vip_senders": {
                    "ceo@company.com": 1,
                    "clients@vip-company.com": 1,
                    "team-lead@company.com": 2
                },
                # 키워드 기반 우선순위
                "urgent_keywords": ["긴급", "urgent", "asap", "즉시", "critical"],
                "important_keywords": ["중요", "important", "review", "검토", "승인"],
                # 자동 처리 규칙
                "auto_ignore_domains": [
                    "@marketing.com",
                    "@newsletter.com",
                    "@promo.com"
                ]
            },

            # VIP 연락처 정보
            "vip_contacts": {
                "ceo@company.com": {
                    "name": "CEO",
                    "title": "최고경영자",
                    "priority": 1,
                    "preferred_communication": "간결하고 핵심만",
                    "notes": "항상 빠른 응답 필요"
                },
                "clients@vip-company.com": {
                    "name": "VIP Client",
                    "title": "주요 고객사",
                    "priority": 1,
                    "preferred_communication": "정중하고 상세하게",
                    "notes": "프로젝트 진행 상황 정기 보고"
                }
            },

            # 커뮤니케이션 스타일 선호도
            "communication_style": {
                "default_tone": "professional_friendly",
                "formality_level": "medium",  # low, medium, high
                "use_emojis": False,
                "signature": "감사합니다.\nJiwon Jeong\n롯데이노베이트 AI Research Team"
            },

            # 작업 컨텍스트
            "current_projects": [
                {
                    "name": "AI 챗봇 개발",
                    "status": "진행중",
                    "stakeholders": ["team-lead@company.com", "pm@company.com"],
                    "priority": "high"
                },
                {
                    "name": "LangGraph 메모리 시스템 연구",
                    "status": "진행중",
                    "stakeholders": ["research-team@company.com"],
                    "priority": "medium"
                }
            ]
        }

    def _initialize_collection(self) -> Dict[str, List[Dict]]:
        """
        지식 컬렉션 초기화

        Returns:
            Dict: 카테고리별 저장된 정보들
        """
        return {
            # 과거 이메일 상호작용 기록
            "email_interactions": [
                {
                    "id": "email_001",
                    "date": "2024-11-25",
                    "from": "team-lead@company.com",
                    "subject": "Q4 프로젝트 진행 상황 공유",
                    "summary": "Q4 프로젝트 마일스톤 달성 현황 공유 및 다음 스프린트 계획 논의",
                    "action_items": ["다음 주 화요일 미팅 참석", "진행 상황 보고서 작성"],
                    "keywords": ["프로젝트", "마일스톤", "Q4"]
                },
                {
                    "id": "email_002",
                    "date": "2024-11-28",
                    "from": "clients@vip-company.com",
                    "subject": "API 문서 검토 요청",
                    "summary": "새로운 인증 서비스 API 문서 검토 및 피드백 요청",
                    "action_items": ["API 문서 검토", "피드백 제공"],
                    "keywords": ["API", "문서", "검토", "인증"]
                }
            ],

            # 사실 정보 (Facts)
            "facts": [
                {
                    "id": "fact_001",
                    "category": "company_policy",
                    "fact": "주말에는 긴급한 경우를 제외하고 미팅을 잡지 않는다",
                    "source": "company_handbook",
                    "date_added": "2024-11-01"
                },
                {
                    "id": "fact_002",
                    "category": "team_process",
                    "fact": "모든 기술 문서는 Confluence에 저장되어야 한다",
                    "source": "team_meeting",
                    "date_added": "2024-11-15"
                },
                {
                    "id": "fact_003",
                    "category": "personal_preference",
                    "fact": "화요일 오전 10시는 주간 팀 미팅 시간이다",
                    "source": "calendar",
                    "date_added": "2024-11-01"
                }
            ],

            # 연락처 정보 (상세)
            "contacts": [
                {
                    "email": "team-lead@company.com",
                    "name": "팀장",
                    "department": "AI Research Team",
                    "relationship": "direct_manager",
                    "last_interaction": "2024-11-25",
                    "interaction_count": 15,
                    "notes": "주간 1:1 미팅 매주 목요일 15시"
                },
                {
                    "email": "pm@company.com",
                    "name": "프로젝트 매니저",
                    "department": "Product Team",
                    "relationship": "collaborator",
                    "last_interaction": "2024-11-20",
                    "interaction_count": 8,
                    "notes": "프로젝트 진행 상황 공유 필요"
                }
            ],

            # 프로젝트 관련 정보
            "projects": [
                {
                    "project_id": "proj_001",
                    "name": "AI 챗봇 개발",
                    "description": "고객 서비스 자동화를 위한 AI 챗봇 시스템 개발",
                    "start_date": "2024-10-01",
                    "expected_end_date": "2024-12-31",
                    "status": "진행중",
                    "team_members": [
                        "jiwon.jeong@company.com",
                        "team-lead@company.com",
                        "pm@company.com"
                    ],
                    "milestones": [
                        {"name": "프로토타입 완성", "date": "2024-11-15", "status": "완료"},
                        {"name": "베타 테스트", "date": "2024-12-15", "status": "예정"}
                    ]
                }
            ],

            # 작업 항목 (Tasks)
            "tasks": [
                {
                    "task_id": "task_001",
                    "title": "API 문서 검토 및 피드백",
                    "description": "VIP 고객사 요청 API 문서 검토",
                    "priority": "high",
                    "due_date": "2024-12-05",
                    "status": "진행중",
                    "related_email": "email_002"
                },
                {
                    "task_id": "task_002",
                    "title": "Q4 진행 상황 보고서 작성",
                    "description": "프로젝트 마일스톤 달성 현황 정리",
                    "priority": "medium",
                    "due_date": "2024-12-10",
                    "status": "대기",
                    "related_email": "email_001"
                }
            ]
        }

    def get_profile(self, section: Optional[str] = None) -> Dict:
        """
        사용자 프로필 조회

        Args:
            section: 특정 섹션만 조회 ("basic_info", "meeting_preferences", etc.)
                    None이면 전체 프로필 반환

        Returns:
            Dict: 요청된 프로필 정보
        """
        if section:
            return self.user_profile.get(section, {})
        return self.user_profile

    def update_profile(self, section: str, key: str, value: Any):
        """
        사용자 프로필 업데이트

        Args:
            section: 프로필 섹션 ("basic_info", "meeting_preferences", etc.)
            key: 업데이트할 키
            value: 새로운 값
        """
        if section in self.user_profile:
            if key in self.user_profile[section]:
                old_value = self.user_profile[section][key]
                self.user_profile[section][key] = value
                print(f"프로필 업데이트 완료: {section}.{key}")
                print(f"  이전 값: {old_value}")
                print(f"  새로운 값: {value}")
            else:
                # 새로운 키 추가
                self.user_profile[section][key] = value
                print(f"새로운 프로필 항목 추가: {section}.{key} = {value}")
        else:
            print(f"섹션을 찾을 수 없습니다: {section}")

    def search_collection(
        self,
        category: str,
        query: Optional[str] = None,
        filters: Optional[Dict] = None
    ) -> List[Dict]:
        """
        컬렉션에서 정보 검색

        Args:
            category: 검색할 카테고리 ("email_interactions", "facts", "contacts", etc.)
            query: 검색 키워드 (간단한 키워드 매칭)
            filters: 필터 조건 (예: {"priority": "high"})

        Returns:
            List[Dict]: 검색 결과
        """
        if category not in self.collection:
            print(f"카테고리를 찾을 수 없습니다: {category}")
            return []

        results = self.collection[category]

        # 키워드 검색
        if query:
            query_lower = query.lower()
            filtered_results = []
            for item in results:
                # 모든 문자열 필드에서 키워드 검색
                item_str = json.dumps(item, ensure_ascii=False).lower()
                if query_lower in item_str:
                    filtered_results.append(item)
            results = filtered_results

        # 필터 적용
        if filters:
            filtered_results = []
            for item in results:
                match = True
                for key, value in filters.items():
                    if key not in item or item[key] != value:
                        match = False
                        break
                if match:
                    filtered_results.append(item)
            results = filtered_results

        return results

    def add_to_collection(
        self,
        category: str,
        data: Dict,
        auto_id: bool = True
    ):
        """
        컬렉션에 새로운 정보 추가

        Args:
            category: 추가할 카테고리
            data: 추가할 데이터
            auto_id: 자동으로 ID 생성 여부
        """
        if category not in self.collection:
            self.collection[category] = []

        # 자동 ID 생성
        if auto_id and "id" not in data:
            existing_ids = [
                item.get("id", "") for item in self.collection[category]
            ]
            # 간단한 ID 생성 (실제로는 UUID 사용 권장)
            new_id = f"{category}_{len(existing_ids) + 1:03d}"
            data["id"] = new_id

        # 타임스탬프 추가
        if "date_added" not in data:
            data["date_added"] = datetime.now().strftime("%Y-%m-%d")

        self.collection[category].append(data)
        print(f"컬렉션에 추가 완료: {category} - ID: {data.get('id', 'N/A')}")

    def get_vip_info(self, email: str) -> Optional[Dict]:
        """
        VIP 연락처 정보 조회

        Args:
            email: 조회할 이메일 주소

        Returns:
            Optional[Dict]: VIP 정보 (없으면 None)
        """
        return self.user_profile["vip_contacts"].get(email)

    def is_priority_sender(self, email: str) -> tuple[bool, int]:
        """
        우선순위 발신자 확인

        Args:
            email: 확인할 이메일 주소

        Returns:
            tuple[bool, int]: (우선순위 발신자 여부, 우선순위 레벨)
        """
        vip_senders = self.user_profile["response_priorities"]["vip_senders"]
        if email in vip_senders:
            return True, vip_senders[email]
        return False, 5  # 기본 우선순위는 5 (최저)

    def should_auto_ignore(self, email_from: str) -> bool:
        """
        자동 무시 대상인지 확인

        Args:
            email_from: 발신자 이메일

        Returns:
            bool: 자동 무시 대상 여부
        """
        auto_ignore_domains = self.user_profile["response_priorities"]["auto_ignore_domains"]
        for domain in auto_ignore_domains:
            if domain in email_from:
                return True
        return False

    def get_formatted_profile_string(self) -> str:
        """
        프롬프트에 삽입할 수 있는 형식의 프로필 문자열 생성

        Returns:
            str: 포맷된 프로필 정보
        """
        basic = self.user_profile["basic_info"]
        meeting = self.user_profile["meeting_preferences"]
        comm = self.user_profile["communication_style"]

        profile_str = f"""
## 사용자 프로필

### 기본 정보
- 이름: {basic['full_name']} ({basic['name']})
- 직책: {basic['title']}
- 부서: {basic['department']}
- 회사: {basic['company']}

### 미팅 선호도
- 선호 미팅 길이: {meeting['preferred_meeting_length']}분
- 선호 요일: {', '.join(meeting['preferred_days'])}
- 선호 시간대: {', '.join(meeting['preferred_times'])}
- 하루 최대 미팅: {meeting['max_meetings_per_day']}개
- 미팅 간 버퍼: {meeting['buffer_between_meetings']}분

### 커뮤니케이션 스타일
- 기본 톤: {comm['default_tone']}
- 격식 수준: {comm['formality_level']}
- 이모지 사용: {comm['use_emojis']}

### 현재 진행 중인 프로젝트
{self._format_projects()}

### VIP 연락처
{self._format_vip_contacts()}
        """
        return profile_str.strip()

    def _format_projects(self) -> str:
        """프로젝트 목록 포맷팅"""
        projects = self.user_profile.get("current_projects", [])
        if not projects:
            return "- 없음"

        formatted = []
        for proj in projects:
            formatted.append(
                f"- {proj['name']} (우선순위: {proj['priority']}, 상태: {proj['status']})"
            )
        return "\n".join(formatted)

    def _format_vip_contacts(self) -> str:
        """VIP 연락처 포맷팅"""
        vip_contacts = self.user_profile.get("vip_contacts", {})
        if not vip_contacts:
            return "- 없음"

        formatted = []
        for email, info in vip_contacts.items():
            formatted.append(
                f"- {info['name']} ({email}): {info['notes']}"
            )
        return "\n".join(formatted)

    def get_statistics(self) -> Dict:
        """
        의미 메모리 통계 정보

        Returns:
            Dict: 저장된 정보의 통계
        """
        return {
            "profile_sections": len(self.user_profile),
            "vip_contacts": len(self.user_profile["vip_contacts"]),
            "current_projects": len(self.user_profile["current_projects"]),
            "collection_stats": {
                category: len(items)
                for category, items in self.collection.items()
            },
            "total_collection_items": sum(
                len(items) for items in self.collection.values()
            )
        }


# 사용자별 의미 메모리 인스턴스 생성을 위한 팩토리 함수
def create_semantic_memory(user_name: str) -> SemanticMemory:
    """
    사용자별 의미 메모리 인스턴스 생성

    Args:
        user_name: 사용자 이름

    Returns:
        SemanticMemory: 새로운 의미 메모리 인스턴스
    """
    return SemanticMemory(user_name)


# 기본 인스턴스 (Jiwon 사용자용)
semantic_memory = create_semantic_memory("Jiwon")
