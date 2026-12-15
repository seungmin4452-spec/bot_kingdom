# 아키텍처

```
[💳 시뮬레이터 (Python)] ── app.logs ──▶ [📈 집계기 (Java Kafka Streams)]
                                               │ kingdom.alerts
                                               ▼
                     REST ──▶ [👑 왕 봇 (Java/Spring)] ── Postgres(king 스키마)
                                 │                ▲
             kingdom.tasks.log   │                │ kingdom.results
             kingdom.tasks.data  ▼                │
                     [📜 로그 봇]  [📊 데이터 봇] ──┘ ── Postgres(metrics 스키마, 읽기 전용)
                                 │
                                 ▼ kingdom.responses (최종 보고서)
```

- 봇들은 서로를 직접 호출하지 않고 **토픽으로만** 소통해요.
- 메시지 형식은 `contracts/schemas`, 토픽 목록은 `contracts/topics.yaml` 이 기준이에요.
- 봇은 켜질 때 `kingdom.agents.registry` 에 자기소개를 발행하고, 왕 봇은 그 목록을 보고 일을 나눠요.
