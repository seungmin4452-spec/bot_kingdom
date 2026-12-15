#!/bin/bash
# 데이터 봇 전용 읽기 전용 계정. metrics 스키마에 SELECT만 가능해요.
# LLM이 만든 SQL을 실행하는 봇이라, DB 권한 자체로 사고를 막는 게 1차 방어선이에요.
set -euo pipefail

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-SQL
    CREATE ROLE ${DATA_BOT_DB_USER} LOGIN PASSWORD '${DATA_BOT_DB_PASSWORD}';
    GRANT CONNECT ON DATABASE ${POSTGRES_DB} TO ${DATA_BOT_DB_USER};
    GRANT USAGE ON SCHEMA metrics TO ${DATA_BOT_DB_USER};
    GRANT SELECT ON ALL TABLES IN SCHEMA metrics TO ${DATA_BOT_DB_USER};
    ALTER DEFAULT PRIVILEGES IN SCHEMA metrics GRANT SELECT ON TABLES TO ${DATA_BOT_DB_USER};
    ALTER ROLE ${DATA_BOT_DB_USER} SET default_transaction_read_only = on;
    ALTER ROLE ${DATA_BOT_DB_USER} SET statement_timeout = '5s';
SQL
