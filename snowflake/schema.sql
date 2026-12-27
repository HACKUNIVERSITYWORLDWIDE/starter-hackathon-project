-- Draft analytics schema. It has not been run against a Snowflake account yet.

CREATE TABLE IF NOT EXISTS incidents (
    id          VARCHAR       NOT NULL PRIMARY KEY,
    title       VARCHAR       NOT NULL,
    severity    VARCHAR       NOT NULL,
    status      VARCHAR       NOT NULL,
    created_at  TIMESTAMP_TZ  NOT NULL
);

CREATE TABLE IF NOT EXISTS incident_history (
    incident_id  VARCHAR       NOT NULL REFERENCES incidents (id),
    occurred_at  TIMESTAMP_TZ  NOT NULL,
    actor_type   VARCHAR       NOT NULL,
    actor_name   VARCHAR       NOT NULL,
    action       VARCHAR       NOT NULL,
    rationale    VARCHAR
);

CREATE TABLE IF NOT EXISTS findings (
    id           VARCHAR  NOT NULL PRIMARY KEY,
    incident_id  VARCHAR  NOT NULL REFERENCES incidents (id),
    statement    VARCHAR  NOT NULL,
    source       VARCHAR  NOT NULL,
    verified     BOOLEAN  NOT NULL DEFAULT FALSE,
    verified_by  VARCHAR
);
