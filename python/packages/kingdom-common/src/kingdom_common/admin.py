"""contracts/topics.yaml 기준으로 토픽을 만들어요.

사용법 (python 폴더에서):  uv run kingdom-create-topics
"""

from confluent_kafka.admin import AdminClient, NewTopic

from kingdom_common.config import load_settings
from kingdom_common.topics import load_topic_specs


def create_topics_main() -> None:
    admin = AdminClient({"bootstrap.servers": load_settings().kafka_bootstrap_servers})
    existing = set(admin.list_topics(timeout=10).topics)

    new_topics = [
        NewTopic(
            spec["name"],
            num_partitions=spec["partitions"],
            replication_factor=spec["replication_factor"],
            config={k: str(v) for k, v in spec["config"].items()},
        )
        for spec in load_topic_specs()
        if spec["name"] not in existing
    ]

    if not new_topics:
        print("모든 토픽이 이미 있어요.")
        return

    for name, future in admin.create_topics(new_topics).items():
        future.result()
        print(f"생성: {name}")
