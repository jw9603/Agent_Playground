"""
메모리 시스템 간단 테스트
===================================
세 가지 메모리 시스템이 정상적으로 작동하는지 확인하는 테스트 스크립트입니다.
"""

def test_episodic_memory():
    """Episodic Memory 테스트"""
    print("=" * 80)
    print("📚 Testing Episodic Memory")
    print("=" * 80)

    from episodic_memory import episodic_memory

    # 통계 확인
    stats = episodic_memory.get_statistics()
    print(f"\n✅ 통계:")
    print(f"   - 전체 예시: {stats['total_examples']}개")
    print(f"   - 성공 사례: {stats['success_examples']}개")
    print(f"   - 실패 사례: {stats['failure_examples']}개")

    # Few-shot 예시 생성
    examples = episodic_memory.get_few_shot_examples(
        classification_type="respond",
        max_examples=2
    )
    print(f"\n✅ Few-shot 예시 (respond 타입, 2개):")
    print(examples[:200] + "...")  # 처음 200자만 출력

    print("\n✅ Episodic Memory 테스트 완료!")


def test_procedural_memory():
    """Procedural Memory 테스트"""
    print("\n" + "=" * 80)
    print("⚙️  Testing Procedural Memory")
    print("=" * 80)

    from procedural_memory import procedural_memory

    # 요약 정보
    summary = procedural_memory.get_summary()
    print(f"\n✅ 요약:")
    print(f"   - 기본 미팅 시간: {summary['meeting_rules_summary']['default_meeting_duration']}분")
    print(f"   - 미팅 간 버퍼: {summary['meeting_rules_summary']['buffer_time']}분")
    print(f"   - 응답 패턴: {summary['total_response_patterns']}개")

    # 지침 생성
    instructions = procedural_memory.get_instructions(context="meeting")
    print(f"\n✅ 미팅 지침:")
    print(instructions[:300] + "...")  # 처음 300자만 출력

    print("\n✅ Procedural Memory 테스트 완료!")


def test_semantic_memory():
    """Semantic Memory 테스트"""
    print("\n" + "=" * 80)
    print("🧠 Testing Semantic Memory")
    print("=" * 80)

    from semantic_memory import semantic_memory

    # 통계
    stats = semantic_memory.get_statistics()
    print(f"\n✅ 통계:")
    print(f"   - VIP 연락처: {stats['vip_contacts']}명")
    print(f"   - 프로젝트: {stats['current_projects']}개")
    print(f"   - 총 컬렉션 항목: {stats['total_collection_items']}개")

    # 프로필 조회
    meeting_prefs = semantic_memory.get_profile("meeting_preferences")
    print(f"\n✅ 미팅 선호도:")
    print(f"   - 선호 미팅 길이: {meeting_prefs['preferred_meeting_length']}분")
    print(f"   - 하루 최대 미팅: {meeting_prefs['max_meetings_per_day']}개")

    # VIP 확인
    is_vip, priority = semantic_memory.is_priority_sender("ceo@company.com")
    print(f"\n✅ VIP 확인 (ceo@company.com):")
    print(f"   - VIP 여부: {is_vip}")
    print(f"   - 우선순위: {priority}")

    # 컬렉션 검색
    emails = semantic_memory.search_collection("email_interactions", query="API")
    print(f"\n✅ 'API' 키워드로 이메일 검색:")
    print(f"   - 검색 결과: {len(emails)}개")

    print("\n✅ Semantic Memory 테스트 완료!")


def test_memory_tools():
    """Memory Tools 테스트"""
    print("\n" + "=" * 80)
    print("🔧 Testing Memory Tools")
    print("=" * 80)

    from memory_tools import search_memory, manage_memory, search_specific_memory

    # search_memory 테스트
    print("\n✅ search_memory 도구 테스트:")
    result = search_memory.invoke({
        "namespace": "email_assistant",
        "user": "Jiwon",
        "memory_type": "collection"
    })
    print(result[:300] + "...")  # 처음 300자만

    # search_specific_memory 테스트
    print("\n✅ search_specific_memory 도구 테스트:")
    result = search_specific_memory.invoke({
        "category": "contacts",
        "max_results": 2
    })
    print(result[:300] + "...")

    print("\n✅ Memory Tools 테스트 완료!")


def run_all_tests():
    """모든 테스트 실행"""
    print("\n" + "🎯" * 40)
    print("메모리 시스템 전체 테스트 시작")
    print("🎯" * 40 + "\n")

    try:
        test_episodic_memory()
        test_procedural_memory()
        test_semantic_memory()
        test_memory_tools()

        print("\n" + "=" * 80)
        print("✅ 모든 테스트 통과!")
        print("=" * 80)
        print("\n📋 테스트 요약:")
        print("   ✅ Episodic Memory - 정상 작동")
        print("   ✅ Procedural Memory - 정상 작동")
        print("   ✅ Semantic Memory - 정상 작동")
        print("   ✅ Memory Tools - 정상 작동")
        print("\n🎉 메모리 시스템이 모두 정상적으로 구현되었습니다!")

    except Exception as e:
        print(f"\n❌ 테스트 실패: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()
