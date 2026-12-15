"""토픽 이름. 원본은 contracts/topics.yaml 이고, tests/test_topics.py 가 일치하는지 검사해요."""

import os
from pathlib import Path
from typing import Any

import yaml

APP_LOGS = "app.logs"
ALERTS = "kingdom.alerts"
REQUESTS = "kingdom.requests"
TASKS_LOG = "kingdom.tasks.log"
TASKS_DATA = "kingdom.tasks.data"
RESULTS = "kingdom.results"
RESPONSES = "kingdom.responses"
AGENTS_REGISTRY = "kingdom.agents.registry"
DLQ = "kingdom.dlq"

ALL_TOPICS = {
    APP_LOGS, ALERTS, REQUESTS, TASKS_LOG, TASKS_DATA,
    RESULTS, RESPONSES, AGENTS_REGISTRY, DLQ,
}


def tasks_for(agent_short_name: str) -> str:
    """봇 이름으로 작업 토픽 이름을 만들어요. 예: "log" → "kingdom.tasks.log" """
    return f"kingdom.tasks.{agent_short_name}"


def contracts_dir() -> Path:
    """contracts/ 폴더 위치. KINGDOM_CONTRACTS_DIR 이 없으면 상위 폴더를 거슬러 올라가며 찾아요."""
    if env := os.getenv("KINGDOM_CONTRACTS_DIR"):
        return Path(env)
    for parent in Path(__file__).resolve().parents:
        candidate = parent / "contracts" / "topics.yaml"
        if candidate.exists():
            return candidate.parent
    raise FileNotFoundError("contracts/topics.yaml 을 찾지 못했어요. KINGDOM_CONTRACTS_DIR 을 설정하세요.")


def load_topic_specs() -> list[dict[str, Any]]:
    """topics.yaml 을 읽어 기본값이 채워진 토픽 설정 목록을 돌려줘요."""
    with open(contracts_dir() / "topics.yaml", encoding="utf-8") as f:
        doc = yaml.safe_load(f)
    defaults = doc.get("defaults", {})
    return [{**defaults, "config": {}, **topic} for topic in doc["topics"]]
