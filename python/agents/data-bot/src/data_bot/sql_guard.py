"""LLM이 만든 SQL을 실행하기 전에 검사해요.

1차 방어선은 DB 권한(읽기 전용 계정)이고, 이건 2차 방어선이에요. 둘 다 필요해요.
"""


def check_sql(sql: str) -> None:
    """
    TODO(Phase 5): 안전하지 않으면 ValueError 를 던지세요.
      - SELECT(또는 WITH ... SELECT) 문 하나만 허용
      - 세미콜론으로 여러 문장 이어붙이기 금지
      - metrics 스키마 외 접근 금지
      - LIMIT 이 없으면 붙이기
    반드시 tests/ 에 우회 시도 케이스 테스트를 같이 작성하세요.
    """
    raise NotImplementedError
