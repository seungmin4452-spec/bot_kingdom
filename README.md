# 🏰 봇 왕국 (Bot Kingdom)

Kafka 기반 멀티 에이전트 장애 대응 시스템.
가짜 결제 서비스에 장애가 나면 집계기가 감지하고, 왕 봇이 로그 봇·데이터 봇에게 조사를 맡겨 보고서를 자동으로 작성해요.

자세한 구조는 [docs/architecture.md](docs/architecture.md) 를 보세요.

## 폴더 구조

| 폴더 | 내용 |
|---|---|
| `contracts/` | 두 언어가 공유하는 메시지 스키마와 토픽 목록 (단일 출처) |
| `infra/` | Postgres 초기화 스크립트 |
| `java/` | Gradle 멀티 프로젝트: 왕 봇, 집계기, 계약 모듈 (IntelliJ에서 이 폴더를 여세요) |
| `python/` | uv 워크스페이스: 공통 라이브러리, 로그 봇, 데이터 봇, 시뮬레이터 |
| `scripts/` | 코드 생성, 장애 실험 스크립트 |
| `docs/` | 아키텍처, 결정 기록(ADR), 장애 실험 결과 |

## 시작하기

```powershell
# 1. 환경변수 파일 만들기
Copy-Item .env.example .env

# 2. 인프라 띄우기 (Kafka, Kafka UI, Postgres)
docker compose up -d

# 3. 토픽 만들기
cd python
uv sync
uv run kingdom-create-topics

# 4. 테스트
uv run pytest

# 5. Java 빌드 (JAVA_HOME 이 JDK 25 를 가리켜야 해요)
cd ..\java
.\gradlew.bat build
```

- Kafka UI: http://localhost:8989
- 왕 봇: http://localhost:8080 (Phase 4부터)

## 규칙
1. 메시지 형식은 `contracts/schemas` 에서만 고치고 `scripts/gen-contracts.ps1` 로 코드를 다시 생성해요. 자세한 규칙은 [contracts/README.md](contracts/README.md)
2. 토픽 이름은 `contracts/topics.yaml` 에만 있어요. 코드의 상수는 테스트로 일치 여부를 검사해요.
3. 비밀값은 `.env` 에만 둬요.
4. 프롬프트는 코드 밖 `.md` 파일로 둬요.

## 로드맵
- [x] Phase 1. 인프라
- [x] Phase 2. 메시지 계약
- [ ] Phase 3. 에코 로그 봇 + 공통 베이스
- [ ] Phase 4. 왕 봇 뼈대 (고정 계획)
- [ ] Phase 5. LLM 붙이기
- [ ] Phase 6. 시뮬레이터 + 집계기 → 🎯 MVP
- [ ] Phase 7. 장애 실험
- [ ] Phase 8. 확장
