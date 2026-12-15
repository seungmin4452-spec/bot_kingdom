"""모든 Python 봇의 베이스 클래스.

새 봇은 BaseAgent 를 상속하고 handle() 하나만 구현하면 돼요.
Kafka 처리(구독, 결과 발행, 커밋, 하트비트, 재시도, DLQ)는 전부 여기서 맡아요.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Capability:
    name: str
    description: str  # 왕 봇의 LLM이 읽고 작업 배분에 써요. 구체적으로 쓰세요.


@dataclass
class AgentSpec:
    name: str                 # 예: "log-bot"
    short_name: str           # 예: "log" → kingdom.tasks.log 를 구독
    version: str = "0.1.0"
    capabilities: list[Capability] = field(default_factory=list)


class BaseAgent(ABC):
    def __init__(self, spec: AgentSpec) -> None:
        self.spec = spec

    @abstractmethod
    def handle(self, instruction: str, context: dict) -> dict:
        """작업 하나를 처리하고 결과 payload(task-result.schema.json)를 돌려줘요."""

    def run(self) -> None:
        """
        TODO(Phase 3): 아래 순서로 구현하세요.
          1. kingdom.agents.registry 에 자기소개 발행 (키 = 봇 이름), 이후 주기적으로 하트비트
          2. kingdom.tasks.{short_name} 구독 (group.id = 봇 이름 → 여러 개 띄우면 파티션을 나눠 가짐)
          3. 메시지마다: 이미 처리한 message_id 인지 확인 → handle() → kingdom.results 발행
          4. 결과 발행이 확인된 뒤에 offset 커밋 (at-least-once)
          5. 예외 시 attempt 를 올려 재시도, 3번 넘으면 kingdom.dlq 로
          6. 종료 시 status=offline 으로 레지스트리 갱신
        """
        raise NotImplementedError("Phase 3에서 구현해요")
