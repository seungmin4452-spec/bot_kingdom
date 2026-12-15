"""Kafka 프로듀서/컨슈머 생성. 봇들은 이 함수들만 써요."""

from confluent_kafka import Consumer, Producer

from kingdom_common.config import load_settings


def make_producer(client_id: str) -> Producer:
    return Producer({
        "bootstrap.servers": load_settings().kafka_bootstrap_servers,
        "client.id": client_id,
        "acks": "all",
        "enable.idempotence": True,   # 재전송 때문에 같은 메시지가 중복 기록되는 걸 막아요
    })


def make_consumer(group_id: str) -> Consumer:
    return Consumer({
        "bootstrap.servers": load_settings().kafka_bootstrap_servers,
        "group.id": group_id,
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False,  # 처리하고 결과를 발행한 뒤에 직접 커밋해요 (at-least-once)
    })
