"""contracts/examples 의 샘플 메시지가 생성된 모델로 검증되는지 확인해요.
스키마를 바꿨는데 샘플이나 생성 코드를 안 고쳤다면 여기서 실패해요."""

import json

import pytest
from kingdom_common.models.agent_registration_schema import AgentRegistration
from kingdom_common.models.alert_schema import Alert
from kingdom_common.models.envelope_schema import Envelope
from kingdom_common.models.log_event_schema import LogEvent
from kingdom_common.models.task_assigned_schema import TaskAssignedPayload
from kingdom_common.models.task_result_schema import TaskResultPayload
from kingdom_common.topics import contracts_dir


def load(name: str) -> dict:
    return json.loads((contracts_dir() / "examples" / name).read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    ("file", "payload_model"),
    [("task-assigned.json", TaskAssignedPayload), ("task-result.json", TaskResultPayload)],
)
def test_envelope_examples(file, payload_model):
    envelope = Envelope.model_validate(load(file))
    payload_model.model_validate(envelope.payload)


@pytest.mark.parametrize(
    ("file", "model"),
    [
        ("alert.json", Alert),
        ("agent-registration.json", AgentRegistration),
        ("log-event.json", LogEvent),
    ],
)
def test_standalone_examples(file, model):
    model.model_validate(load(file))
