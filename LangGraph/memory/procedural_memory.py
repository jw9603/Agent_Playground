"""
Procedural Memory (절차 메모리)
===================================
특정 작업을 수행하는 방법에 대한 지식을 저장하는 메모리 시스템입니다.
이메일 에이전트에서는 시스템 프롬프트와 규칙들을 관리합니다.

주요 기능:
- 미팅 일정 규칙: 기본 시간, 버퍼 타임 등
- 이메일 작성 스타일: 톤, 형식, 서명 패턴
- 응답 패턴: 다양한 상황별 응답 템플릿
"""

from typing import Dict, List, Optional
from datetime import datetime


class ProceduralMemory:
    """
    절차 메모리 클래스

    에이전트가 작업을 수행하는 방법에 대한 규칙과 절차를 저장합니다.
    시스템 프롬프트에 주입되어 일관된 동작을 보장합니다.
    """

    def __init__(self):
        """
        절차 메모리 초기화

        미팅 규칙, 이메일 작성 스타일, 응답 패턴 등을 초기화합니다.
        """
        # 미팅 일정 관련 절차적 규칙
        self.meeting_rules = self._initialize_meeting_rules()

        # 이메일 작성 스타일 및 톤 규칙
        self.writing_style = self._initialize_writing_style()

        # 상황별 응답 패턴
        self.response_patterns = self._initialize_response_patterns()

        # 캘린더 도구 사용 규칙
        self.calendar_rules = self._initialize_calendar_rules()

    def _initialize_meeting_rules(self) -> Dict:
        """
        미팅 일정 규칙 초기화

        Returns:
            Dict: 미팅 일정 생성 시 적용할 규칙들
        """
        return {
            # 기본 미팅 시간 (분)
            "default_duration": {
                "quick_sync": 15,        # 빠른 동기화 미팅
                "regular_meeting": 30,   # 일반 미팅
                "deep_dive": 60,         # 심도 있는 논의
                "workshop": 120          # 워크샵
            },

            # 미팅 간 버퍼 타임 (분)
            "buffer_time": {
                "between_meetings": 15,   # 미팅 사이 휴식 시간
                "lunch_break": 90,        # 점심 시간
                "end_of_day": 30          # 하루 마무리 시간
            },

            # 선호하는 미팅 시간대
            "preferred_time_slots": {
                "morning": "10:00-12:00",    # 오전 선호 시간
                "afternoon": "14:00-16:00",  # 오후 선호 시간
                "avoid": ["12:00-13:00", "18:00-09:00"]  # 피해야 할 시간
            },

            # 미팅 타입별 우선순위
            "priority": {
                "vip_client": 1,      # VIP 고객 - 최우선
                "ceo_request": 1,     # CEO 요청 - 최우선
                "team_meeting": 2,    # 팀 미팅 - 높음
                "1on1": 2,            # 1:1 미팅 - 높음
                "general": 3          # 일반 미팅 - 보통
            },

            # 자동 거절 조건
            "auto_decline": {
                "too_short_notice": 2,  # 2시간 이내 요청은 거절
                "max_meetings_per_day": 6,  # 하루 최대 미팅 수
                "weekend_meetings": False   # 주말 미팅 불가
            }
        }

    def _initialize_writing_style(self) -> Dict:
        """
        이메일 작성 스타일 규칙 초기화

        Returns:
            Dict: 이메일 작성 시 적용할 스타일 가이드
        """
        return {
            # 톤(어조) 설정
            "tone": {
                "default": "professional_friendly",  # 기본: 전문적이면서 친근함
                "vip_client": "formal_respectful",   # VIP: 격식있고 존중하는
                "team_member": "casual_collaborative",  # 팀원: 캐주얼하고 협력적
                "ceo": "concise_respectful"          # CEO: 간결하고 존중하는
            },

            # 인사말 패턴
            "greetings": {
                "formal": "안녕하세요 {name}님,",
                "casual": "안녕하세요 {name}님,",
                "respectful": "존경하는 {name}님께,"
            },

            # 마무리 인사
            "closings": {
                "formal": "감사합니다.\n\n{sender_name} 드림",
                "casual": "감사합니다!\n\n{sender_name}",
                "respectful": "항상 감사드립니다.\n\n{sender_name} 올림"
            },

            # 문장 스타일 가이드
            "sentence_style": {
                "max_length": 100,  # 한 문장 최대 길이
                "use_bullet_points": True,  # 불릿 포인트 사용 권장
                "paragraph_spacing": True,  # 문단 간격 사용
                "avoid_jargon": False  # 전문 용어 사용 가능
            },

            # 응답 시간 안내
            "response_time_guidance": {
                "urgent": "2시간 이내",
                "important": "당일 중",
                "normal": "1-2일 이내"
            }
        }

    def _initialize_response_patterns(self) -> Dict:
        """
        상황별 응답 패턴 초기화

        Returns:
            Dict: 다양한 상황에 대한 응답 템플릿
        """
        return {
            # 미팅 요청에 대한 응답
            "meeting_request": {
                "accept": """
안녕하세요 {requester}님,

미팅 요청 감사드립니다. {preferred_day} {time_slot}에 {duration}분 미팅으로 일정을 잡았습니다.

미팅 주제: {subject}
참석자: {attendees}

미팅 전 준비가 필요한 사항이 있다면 미리 알려주시기 바랍니다.

감사합니다.
{sender_name}
                """,
                "decline": """
안녕하세요 {requester}님,

미팅 요청을 주셔서 감사합니다만, 해당 시간대에는 다른 일정이 있어 참석이 어렵습니다.
{alternative_times}에 가능하신지 확인 부탁드립니다.

감사합니다.
{sender_name}
                """,
                "reschedule": """
안녕하세요 {requester}님,

예정되었던 미팅 일정을 {reason}(으)로 인해 조정이 필요할 것 같습니다.
{new_time}으로 변경이 가능하신지 확인 부탁드립니다.

불편을 드려 죄송합니다.
{sender_name}
                """
            },

            # 정보 요청에 대한 응답
            "info_request": {
                "provide_info": """
안녕하세요 {requester}님,

문의하신 {topic}에 대해 안내드립니다:

{information}

추가로 궁금하신 사항이 있으시면 언제든지 말씀해 주세요.

감사합니다.
{sender_name}
                """,
                "need_clarification": """
안녕하세요 {requester}님,

문의 주신 내용을 정확히 이해하기 위해 몇 가지 확인이 필요합니다:

{questions}

위 내용 확인 후 신속히 답변드리겠습니다.

감사합니다.
{sender_name}
                """,
                "redirect": """
안녕하세요 {requester}님,

문의하신 {topic}는 {responsible_person}이(가) 더 자세히 안내해 드릴 수 있을 것 같습니다.
{contact_info}로 연락 부탁드립니다.

감사합니다.
{sender_name}
                """
            },

            # 긴급 상황 응답
            "urgent_response": {
                "acknowledge": """
안녕하세요 {requester}님,

긴급 요청 확인했습니다. 최우선으로 처리하여 {timeframe} 이내로 회신드리겠습니다.

감사합니다.
{sender_name}
                """,
                "escalate": """
안녕하세요 {requester}님,

긴급 요청 확인했습니다. 해당 사안은 {escalation_person}에게 즉시 전달하였으며,
빠른 시일 내에 연락드릴 예정입니다.

감사합니다.
{sender_name}
                """
            }
        }

    def _initialize_calendar_rules(self) -> Dict:
        """
        캘린더 도구 사용 규칙 초기화

        Returns:
            Dict: 캘린더 확인 및 일정 생성 시 적용할 규칙
        """
        return {
            # 캘린더 확인 우선순위
            "check_priority": [
                "check_availability_first",  # 항상 먼저 가능 시간 확인
                "respect_buffer_times",      # 버퍼 타임 존중
                "avoid_double_booking"       # 중복 예약 방지
            ],

            # 자동 일정 생성 조건
            "auto_schedule": {
                "enabled": True,
                "requires_confirmation": True,  # 확인 필요
                "min_notice_hours": 4,          # 최소 4시간 전 통보
                "max_attendees_without_confirm": 3  # 3명 이하만 자동 생성
            },

            # 일정 충돌 해결 방법
            "conflict_resolution": {
                "priority_based": True,      # 우선순위 기반 해결
                "suggest_alternatives": 3,   # 3개의 대안 시간 제시
                "buffer_for_alternatives": 30  # 대안 시간 간격 (분)
            }
        }

    def get_instructions(self, context: Optional[str] = None) -> str:
        """
        에이전트 지침 문자열 생성

        Args:
            context: 특정 컨텍스트 (예: "meeting", "writing", "calendar")

        Returns:
            str: 시스템 프롬프트에 삽입할 지침 문자열
        """
        instructions = []

        # 기본 지침
        instructions.append("""
## 기본 동작 원칙
- 항상 사용자의 시간을 가장 효율적으로 활용하도록 노력하세요.
- 중요한 이메일은 즉시 처리하고, 긴급하지 않은 것은 나중에 처리하세요.
- 불확실한 경우 사용자에게 확인을 요청하세요.
        """)

        # 미팅 관련 지침
        if context in [None, "meeting"]:
            instructions.append(f"""
## 미팅 일정 관리 규칙
- 미팅 기본 시간: 일반 미팅 {self.meeting_rules['default_duration']['regular_meeting']}분
- 미팅 간 버퍼: {self.meeting_rules['buffer_time']['between_meetings']}분 확보
- 선호 시간대: 오전 {self.meeting_rules['preferred_time_slots']['morning']}, 오후 {self.meeting_rules['preferred_time_slots']['afternoon']}
- 하루 최대 미팅: {self.meeting_rules['auto_decline']['max_meetings_per_day']}개
- 점심시간({self.meeting_rules['preferred_time_slots']['avoid'][0]})에는 미팅을 잡지 마세요.
            """)

        # 이메일 작성 지침
        if context in [None, "writing"]:
            instructions.append(f"""
## 이메일 작성 가이드
- 기본 톤: {self.writing_style['tone']['default']}
- VIP 고객에게는 {self.writing_style['tone']['vip_client']} 톤을 사용하세요.
- 팀원에게는 {self.writing_style['tone']['team_member']} 톤을 사용하세요.
- 문장은 간결하게 작성하고, 복잡한 내용은 불릿 포인트를 사용하세요.
- 긴급한 경우: {self.writing_style['response_time_guidance']['urgent']} 내 응답
- 중요한 경우: {self.writing_style['response_time_guidance']['important']} 내 응답
            """)

        # 캘린더 도구 사용 지침
        if context in [None, "calendar"]:
            instructions.append("""
## 캘린더 도구 사용 규칙
- 미팅을 잡기 전에 항상 check_calendar_availability로 가능 시간을 확인하세요.
- 중복 예약이 발생하지 않도록 주의하세요.
- 일정 충돌 시 우선순위를 고려하여 대안 시간을 제시하세요.
            """)

        return "\n".join(instructions)

    def get_response_template(
        self,
        response_type: str,
        sub_type: str,
        **kwargs
    ) -> str:
        """
        응답 템플릿 가져오기

        Args:
            response_type: 응답 타입 ("meeting_request", "info_request", "urgent_response")
            sub_type: 세부 타입 ("accept", "decline", "provide_info" 등)
            **kwargs: 템플릿에 채울 값들

        Returns:
            str: 포맷된 응답 템플릿
        """
        try:
            template = self.response_patterns[response_type][sub_type]
            return template.format(**kwargs)
        except KeyError:
            return f"템플릿을 찾을 수 없습니다: {response_type}/{sub_type}"

    def update_rule(self, category: str, key: str, value):
        """
        절차 규칙 업데이트

        Args:
            category: 규칙 카테고리 ("meeting_rules", "writing_style", etc.)
            key: 업데이트할 키
            value: 새로운 값
        """
        if hasattr(self, category):
            rule_dict = getattr(self, category)
            if key in rule_dict:
                rule_dict[key] = value
                print(f"규칙 업데이트 완료: {category}.{key} = {value}")
            else:
                print(f"키를 찾을 수 없습니다: {category}.{key}")
        else:
            print(f"카테고리를 찾을 수 없습니다: {category}")

    def get_summary(self) -> Dict:
        """
        절차 메모리 요약 정보 반환

        Returns:
            Dict: 주요 규칙들의 요약
        """
        return {
            "meeting_rules_summary": {
                "default_meeting_duration": self.meeting_rules['default_duration']['regular_meeting'],
                "buffer_time": self.meeting_rules['buffer_time']['between_meetings'],
                "max_meetings_per_day": self.meeting_rules['auto_decline']['max_meetings_per_day']
            },
            "writing_style_summary": {
                "default_tone": self.writing_style['tone']['default'],
                "use_bullet_points": self.writing_style['sentence_style']['use_bullet_points']
            },
            "total_response_patterns": sum(
                len(patterns) for patterns in self.response_patterns.values()
            )
        }


# 싱글톤 인스턴스 생성 (모듈 임포트 시 자동 생성)
procedural_memory = ProceduralMemory()
