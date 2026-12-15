"""환경변수에서 설정을 읽어요. 기본값은 docker-compose.yml 의 로컬 개발 환경 기준이에요."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    kafka_bootstrap_servers: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")


def load_settings() -> Settings:
    return Settings()
