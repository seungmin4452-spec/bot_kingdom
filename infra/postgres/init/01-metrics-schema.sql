-- 데이터 봇이 조회하는 지표 데이터.
-- 왕 봇의 테이블(king 스키마)은 왕 봇이 Flyway로 직접 관리해요.
CREATE SCHEMA IF NOT EXISTS metrics;

-- 1분 단위 결제 지표 (Phase 6에서 시뮬레이터가 채워요)
CREATE TABLE IF NOT EXISTS metrics.payment_minutely (
    minute          TIMESTAMPTZ NOT NULL,
    service         TEXT        NOT NULL,
    pg_provider     TEXT        NOT NULL,
    total_count     INTEGER     NOT NULL,
    error_count     INTEGER     NOT NULL,
    p95_latency_ms  INTEGER     NOT NULL,
    PRIMARY KEY (minute, service, pg_provider)
);

COMMENT ON TABLE metrics.payment_minutely IS '1분 단위 결제 요청 수, 에러 수, p95 지연시간';

-- 배포 이력 (장애 원인 추정용)
CREATE TABLE IF NOT EXISTS metrics.deployments (
    id           BIGSERIAL   PRIMARY KEY,
    service      TEXT        NOT NULL,
    version      TEXT        NOT NULL,
    deployed_at  TIMESTAMPTZ NOT NULL,
    description  TEXT
);
