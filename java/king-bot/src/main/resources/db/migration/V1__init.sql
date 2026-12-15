-- 왕 봇의 상태 저장소. 상태 전이: PENDING → ASSIGNED → DONE / FAILED / TIMEOUT

CREATE TABLE requests (
    request_id    TEXT        PRIMARY KEY,
    source        TEXT        NOT NULL,              -- 'api' | 'alert'
    question      TEXT        NOT NULL,
    status        TEXT        NOT NULL,
    report        TEXT,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE tasks (
    task_id       TEXT        PRIMARY KEY,
    request_id    TEXT        NOT NULL REFERENCES requests (request_id),
    agent         TEXT        NOT NULL,
    instruction   TEXT        NOT NULL,
    status        TEXT        NOT NULL,
    attempt       INTEGER     NOT NULL DEFAULT 1,
    deadline      TIMESTAMPTZ,
    result        JSONB,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_tasks_request ON tasks (request_id);
CREATE INDEX idx_tasks_open_deadline ON tasks (deadline) WHERE status IN ('PENDING', 'ASSIGNED');

-- 이미 처리한 메시지 기록. 같은 message_id 가 다시 와도 무시해요 (at-least-once + 멱등 처리)
CREATE TABLE processed_messages (
    message_id    TEXT        PRIMARY KEY,
    processed_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);
