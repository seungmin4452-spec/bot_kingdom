from kingdom_common import topics


def test_constants_match_topics_yaml():
    names_in_yaml = {spec["name"] for spec in topics.load_topic_specs()}
    assert topics.ALL_TOPICS == names_in_yaml, (
        "topics.py 상수와 contracts/topics.yaml 이 달라요. topics.yaml 기준으로 맞춰주세요."
    )


def test_registry_topic_is_compacted():
    spec = next(s for s in topics.load_topic_specs() if s["name"] == topics.AGENTS_REGISTRY)
    assert spec["config"]["cleanup.policy"] == "compact"
