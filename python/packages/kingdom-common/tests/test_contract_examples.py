"""contracts/ 의 샘플 메시지로 계약을 검증해요. Java 쪽 ContractExamplesTest 와 같은 샘플을 써요.

- 정상 샘플: JSON Schema 검증 통과 + 생성된 Pydantic 모델로 읽기 + 다시 써도 검증 통과
- 잘못된 샘플(examples/invalid): JSON Schema 검증에서 반드시 거부
"""

import json
import uuid
from datetime import UTC, datetime
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from kingdom_common.models.agent_registration_schema import AgentRegistration
from kingdom_common.models.alert_schema import Alert
from kingdom_common.models.envelope_schema import Envelope, Type
from kingdom_common.models.log_event_schema import LogEvent
from kingdom_common.models.task_assigned_schema import TaskAssignedPayload
from kingdom_common.models.task_result_schema import Status, TaskResultPayload
from kingdom_common.topics import contracts_dir
from pydantic import BaseModel
from referencing import Registry, Resource

ID_BASE = "https://bot-kingdom.local/schemas/"
CONTRACTS = contracts_dir()


def _load_registry() -> Registry:
    resources = []
    for path in (CONTRACTS / "schemas").glob("*.schema.json"):
        schema = json.loads(path.read_text(encoding="utf-8"))
        resources.append((schema["$id"], Resource.from_contents(schema)))
    return Registry().with_resources(resources)


REGISTRY = _load_registry()


def schema_errors(schema_name: str, instance: dict) -> list[str]:
    schema = REGISTRY.contents(f"{ID_BASE}{schema_name}.schema.json")
    # 2020-12 에서 format(uuid, date-time)은 기본이 '참고용'이라, 실제로 검사하도록 켜요
    validator = Draft202012Validator(
        schema, registry=REGISTRY, format_checker=Draft202012Validator.FORMAT_CHECKER
    )
    return [f"{'/'.join(map(str, e.path))}: {e.message}" for e in validator.iter_errors(instance)]


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


# ---------- 정상 샘플 ----------

VALID = [
    ("task-assigned.json", "envelope", Envelope),
    ("task-result.json", "envelope", Envelope),
    ("alert.json", "alert", Alert),
    ("agent-registration.json", "agent-registration", AgentRegistration),
    ("log-event.json", "log-event", LogEvent),
]


@pytest.mark.parametrize(("file", "schema", "model"), VALID)
def test_valid_example_passes_schema_and_round_trips(
    file: str, schema: str, model: type[BaseModel]
):
    original = load(CONTRACTS / "examples" / file)
    assert schema_errors(schema, original) == []

    # 생성된 모델로 읽고 다시 JSON 으로 써도 여전히 계약을 지키는지 (Python 이 보내는 메시지도 유효한지)
    rewritten = json.loads(model.model_validate(original).model_dump_json(exclude_none=True))
    assert schema_errors(schema, rewritten) == [], f"{file} (Python 직렬화 후)"


def test_envelope_payload_converts_to_typed_payload():
    assigned = Envelope.model_validate(load(CONTRACTS / "examples" / "task-assigned.json"))
    assert assigned.type == Type.task_assigned
    assert "payment-api" in TaskAssignedPayload.model_validate(assigned.payload).instruction

    result = Envelope.model_validate(load(CONTRACTS / "examples" / "task-result.json"))
    payload = TaskResultPayload.model_validate(result.payload)
    assert payload.status == Status.success
    assert payload.usage.output_tokens == 340


def test_message_built_in_python_is_valid():
    envelope = Envelope(
        message_id=uuid.uuid4(),
        schema_version=1,
        request_id="req-python-1",
        task_id="task-python-1",
        type=Type.task_assigned,
        agent="data-bot",
        attempt=1,
        created_at=datetime.now(UTC),
        payload=TaskAssignedPayload(instruction="최근 15분 에러율 조회").model_dump(exclude_none=True),
    )
    assert schema_errors("envelope", json.loads(envelope.model_dump_json(exclude_none=True))) == []


# ---------- 잘못된 샘플 ----------

INVALID = sorted((CONTRACTS / "examples" / "invalid").glob("*.json"))


@pytest.mark.parametrize("path", INVALID, ids=[p.name for p in INVALID])
def test_invalid_example_is_rejected(path: Path):
    schema = path.name.split("--")[0]
    errors = schema_errors(schema, load(path))
    assert errors, f"{path.name} 은(는) 거부돼야 하는데 검증을 통과했어요"
    print(f"{path.name} → {errors}")
