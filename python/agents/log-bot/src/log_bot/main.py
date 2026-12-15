"""로그 봇: 서비스와 시간 범위를 받아 에러 로그를 요약하고 원인을 추정해요.

실행 (python 폴더에서):  uv run log-bot
"""

from kingdom_common.base_agent import AgentSpec, BaseAgent, Capability

SPEC = AgentSpec(
    name="log-bot",
    short_name="log",
    capabilities=[
        Capability(
            name="summarize_errors",
            description="서비스와 시간 범위를 받아 에러 로그를 요약하고 원인을 추정한다",
        ),
    ],
)


class LogBot(BaseAgent):
    def handle(self, instruction: str, context: dict) -> dict:
        # TODO(Phase 3): 받은 내용을 그대로 돌려주는 에코 구현
        # TODO(Phase 5): app.logs 에서 로그를 모아 Claude로 요약 (prompts/summarize.md)
        raise NotImplementedError


def main() -> None:
    LogBot(SPEC).run()


if __name__ == "__main__":
    main()
