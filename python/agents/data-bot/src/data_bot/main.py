"""데이터 봇: 질문을 SQL로 바꿔 metrics 스키마를 조회해요. (읽기 전용 계정 사용)

실행 (python 폴더에서):  uv run data-bot
"""

from kingdom_common.base_agent import AgentSpec, BaseAgent, Capability

SPEC = AgentSpec(
    name="data-bot",
    short_name="data",
    capabilities=[
        Capability(
            name="query_metrics",
            description="결제 지표(1분 단위 요청 수, 에러 수, p95 지연)와 배포 이력을 SQL로 조회한다",
        ),
    ],
)


class DataBot(BaseAgent):
    def handle(self, instruction: str, context: dict) -> dict:
        # TODO(Phase 3): 에코 구현
        # TODO(Phase 5): Claude로 SQL 생성 → sql_guard 검사 → 읽기 전용 계정으로 실행 → 결과 해석
        raise NotImplementedError


def main() -> None:
    DataBot(SPEC).run()


if __name__ == "__main__":
    main()
