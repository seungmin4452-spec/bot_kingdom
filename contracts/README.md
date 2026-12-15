# 메시지 계약 (contracts)

Java와 Python이 공유하는 **단일 진실 공급원**이에요. 메시지 형식은 여기서만 바꿔요.

| 경로 | 내용 |
|---|---|
| `schemas/` | JSON Schema (draft 2020-12). `$id` 는 `https://bot-kingdom.local/schemas/<파일>` (실제 주소가 아니라 이름표예요) |
| `topics.yaml` | 토픽 이름·파티션·설정 |
| `examples/` | 정상 샘플. 양쪽 언어 테스트가 **통과**해야 해요 |
| `examples/invalid/` | 잘못된 샘플. 양쪽 언어 테스트가 **거부**해야 해요. 파일 이름 `<스키마>--<이유>.json` |

## 코드 생성
- **Python**: `scripts/gen-contracts.ps1` → `python/packages/kingdom-common/src/kingdom_common/models/` (커밋해요)
- **Java**: Gradle 빌드 때 자동 생성 → `java/contracts-java/build/generated-sources/js2p/` (커밋 안 해요)
- 클래스 이름은 스키마의 `title` 을 따라가서 양쪽이 같아요 (`Envelope`, `TaskAssignedPayload` ...)
- `existingJavaType` 은 Java 생성기 전용 키워드예요. 자유 형식 객체를 `Map<String, Object>` 로 만들어요. 다른 도구는 무시해요

## 봉투(envelope)와 payload
- 작업 메시지는 모두 `envelope.schema.json` 형식이고, 내용은 `payload` 에 들어가요.
- `type` 에 따라 `payload` 형식이 정해져요 (스키마의 `allOf` + `if/then`):
  - `task.assigned` → `task-assigned.schema.json`
  - `task.result`, `task.failed` → `task-result.schema.json`
- 이 조건은 **검증기**가 확인해요. 코드 생성기는 무시하니, 코드에서는 `payload` 를 맞는 모델로 변환해서 써요.
- `format`(uuid, date-time)은 검증할 때 반드시 검사를 켜요 (2020-12 기본값은 검사 안 함).

## 호환성 규칙
봇들은 따로 배포되니까, 계약을 바꿀 때 이미 돌고 있는 봇이 깨지면 안 돼요.

| 변경 | 허용 | 비고 |
|---|---|---|
| 선택 필드 추가 | ✅ | 받는 쪽은 모르는 필드를 무시해요 (`additionalProperties` 를 막지 않아요) |
| enum 값 추가 | ⚠️ | 받는 쪽이 모르는 값을 처리할 수 있을 때만. 먼저 받는 쪽부터 배포 |
| 필수 필드 추가 | ❌ | 대신 선택 필드로 추가하고 기본값을 정해요 |
| 필드 삭제·이름 변경·타입 변경 | ❌ | 꼭 필요하면 `schema_version` 을 올리고 새 형식과 옛 형식을 한동안 같이 처리 |

## 계약을 바꾸는 순서
1. `schemas/` 수정
2. `examples/` (필요하면 `examples/invalid/`) 수정
3. `.\scripts\gen-contracts.ps1` 실행
4. 양쪽 테스트 실행: `cd python; uv run pytest` / `cd java; .\gradlew.bat :contracts-java:test`
