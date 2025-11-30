"""
Episodic Memory (에피소드 메모리)
===================================
과거의 구체적인 사건이나 경험을 저장하는 메모리 시스템입니다.
이메일 에이전트에서는 이메일 분류(triage)의 성공/실패 사례를 Few-shot examples로 저장합니다.

주요 기능:
- 성공 사례: 올바르게 분류된 이메일 예시 (긴급 요청, VIP 미팅 등)
- 실패 사례: 잘못 분류되거나 무시해야 할 이메일 예시 (스팸, 뉴스레터 등)
- Few-shot learning을 통해 LLM이 더 정확하게 이메일을 분류하도록 학습
"""

from typing import List, Dict, Literal


class EpisodicMemory:
    """
    에피소드 메모리 클래스

    이메일 분류의 성공/실패 사례를 저장하고 관리합니다.
    Few-shot 프롬프트로 활용되어 LLM의 분류 정확도를 향상시킵니다.
    """

    def __init__(self):
        """
        에피소드 메모리 초기화

        성공/실패 예시를 각각의 카테고리(respond, ignore, notify)별로 저장합니다.
        """
        # 성공 사례: 올바르게 분류된 이메일 예시들
        self.success_examples = self._initialize_success_examples()

        # 실패 사례: 잘못 분류되거나 주의가 필요한 이메일 예시들
        self.failure_examples = self._initialize_failure_examples()

    def _initialize_success_examples(self) -> List[Dict]:
        """
        성공 사례 초기화

        Returns:
            List[Dict]: 성공적으로 처리된 이메일 예시 목록
            각 예시는 email, classification, reasoning을 포함
        """
        return [
            {
                "email": {
                    "from": "CEO <ceo@company.com>",
                    "subject": "긴급: 고객사 미팅 일정 조율 필요",
                    "body": "내일 오전 중으로 주요 고객사와 미팅을 잡아야 합니다. 가능한 시간대를 확인해주세요."
                },
                "classification": "respond",
                "reasoning": "CEO의 긴급 미팅 요청으로 즉각적인 응답과 일정 조율이 필요합니다."
            },
            {
                "email": {
                    "from": "VIP Client <vip@client.com>",
                    "subject": "프로젝트 진행 상황 문의",
                    "body": "현재 진행 중인 프로젝트의 상태를 확인하고 싶습니다. 이번 주 중으로 미팅이 가능할까요?"
                },
                "classification": "respond",
                "reasoning": "VIP 고객의 프로젝트 문의 및 미팅 요청으로 신속한 답변이 필요합니다."
            },
            {
                "email": {
                    "from": "TeamMate <teammate@company.com>",
                    "subject": "오늘 병가 신청합니다",
                    "body": "몸이 좋지 않아 오늘 병가를 사용하겠습니다. 진행 중이던 작업은 내일 이어서 하겠습니다."
                },
                "classification": "notify",
                "reasoning": "팀원의 병가 보고로 알고 있어야 하지만 답장은 필요하지 않습니다."
            },
            {
                "email": {
                    "from": "Build System <noreply@jenkins.com>",
                    "subject": "빌드 실패: main 브랜치",
                    "body": "최근 커밋으로 인해 main 브랜치의 빌드가 실패했습니다. 에러 로그를 확인해주세요."
                },
                "classification": "notify",
                "reasoning": "시스템 알림으로 중요한 정보이지만 자동화된 메시지이므로 답장이 불필요합니다."
            }
        ]

    def _initialize_failure_examples(self) -> List[Dict]:
        """
        실패 사례 초기화

        Returns:
            List[Dict]: 무시해야 할 이메일 예시 목록
            스팸, 마케팅, 뉴스레터 등 응답이 불필요한 이메일들
        """
        return [
            {
                "email": {
                    "from": "Marketing <marketing@promo.com>",
                    "subject": "🎉 특별 할인! 지금 바로 확인하세요!",
                    "body": "이번 주 한정 특별 할인! 최대 80% 할인된 가격으로 제공됩니다. 놓치지 마세요!"
                },
                "classification": "ignore",
                "reasoning": "마케팅 프로모션 이메일로 업무와 무관하며 답장이 불필요합니다."
            },
            {
                "email": {
                    "from": "Newsletter <newsletter@techblog.com>",
                    "subject": "이번 주의 기술 뉴스",
                    "body": "이번 주 주요 기술 뉴스를 정리했습니다. AI, 클라우드, 보안 등 다양한 주제를 다룹니다."
                },
                "classification": "ignore",
                "reasoning": "기술 뉴스레터로 정보성 콘텐츠이지만 개인적으로 구독한 것이며 답장이 불필요합니다."
            },
            {
                "email": {
                    "from": "HR Department <hr@company.com>",
                    "subject": "전사 공지: 다음 주 회사 행사 안내",
                    "body": "다음 주 목요일 오후 3시에 전사 타운홀 미팅이 있을 예정입니다. 많은 참여 부탁드립니다."
                },
                "classification": "ignore",
                "reasoning": "전사 공지사항으로 일방적인 정보 전달이며 개별 답장이 필요하지 않습니다."
            }
        ]

    def get_few_shot_examples(
        self,
        classification_type: Literal["respond", "ignore", "notify", "all"] = "all",
        max_examples: int = 5
    ) -> str:
        """
        Few-shot 프롬프트용 예시 문자열 생성

        Args:
            classification_type: 가져올 분류 타입 ("respond", "ignore", "notify", "all")
            max_examples: 반환할 최대 예시 개수

        Returns:
            str: 프롬프트에 삽입할 수 있는 포맷된 예시 문자열
        """
        # 성공 사례와 실패 사례를 합침
        all_examples = self.success_examples + self.failure_examples

        # 분류 타입으로 필터링
        if classification_type != "all":
            all_examples = [
                ex for ex in all_examples
                if ex["classification"] == classification_type
            ]

        # 최대 개수만큼만 선택
        selected_examples = all_examples[:max_examples]

        # 프롬프트 형식으로 포맷팅
        formatted_examples = []
        for i, example in enumerate(selected_examples, 1):
            email = example["email"]
            formatted = f"""
예시 {i}:
From: {email['from']}
Subject: {email['subject']}
Body: {email['body']}

분류: {example['classification'].upper()}
근거: {example['reasoning']}
"""
            formatted_examples.append(formatted)

        return "\n".join(formatted_examples)

    def add_example(
        self,
        email: Dict,
        classification: Literal["respond", "ignore", "notify"],
        reasoning: str,
        is_success: bool = True
    ):
        """
        새로운 예시를 에피소드 메모리에 추가

        Args:
            email: 이메일 정보 (from, subject, body)
            classification: 분류 결과
            reasoning: 분류 근거
            is_success: 성공 사례인지 실패 사례인지 여부
        """
        new_example = {
            "email": email,
            "classification": classification,
            "reasoning": reasoning
        }

        if is_success:
            self.success_examples.append(new_example)
        else:
            self.failure_examples.append(new_example)

    def get_statistics(self) -> Dict:
        """
        에피소드 메모리 통계 정보 반환

        Returns:
            Dict: 성공/실패 사례 개수 및 분류별 통계
        """
        all_examples = self.success_examples + self.failure_examples

        stats = {
            "total_examples": len(all_examples),
            "success_examples": len(self.success_examples),
            "failure_examples": len(self.failure_examples),
            "by_classification": {
                "respond": len([ex for ex in all_examples if ex["classification"] == "respond"]),
                "ignore": len([ex for ex in all_examples if ex["classification"] == "ignore"]),
                "notify": len([ex for ex in all_examples if ex["classification"] == "notify"])
            }
        }

        return stats


# 싱글톤 인스턴스 생성 (모듈 임포트 시 자동 생성)
episodic_memory = EpisodicMemory()
