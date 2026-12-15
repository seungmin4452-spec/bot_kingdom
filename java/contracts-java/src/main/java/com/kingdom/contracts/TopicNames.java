package com.kingdom.contracts;

/**
 * 토픽 이름 상수. 원본은 contracts/topics.yaml 이고,
 * TopicNamesTest 가 두 곳이 일치하는지 검사해요.
 */
public final class TopicNames {

    public static final String APP_LOGS = "app.logs";
    public static final String ALERTS = "kingdom.alerts";
    public static final String REQUESTS = "kingdom.requests";
    public static final String TASKS_LOG = "kingdom.tasks.log";
    public static final String TASKS_DATA = "kingdom.tasks.data";
    public static final String RESULTS = "kingdom.results";
    public static final String RESPONSES = "kingdom.responses";
    public static final String AGENTS_REGISTRY = "kingdom.agents.registry";
    public static final String DLQ = "kingdom.dlq";

    /** 봇 이름으로 작업 토픽 이름을 만들어요. 예: "log" → "kingdom.tasks.log" */
    public static String tasksFor(String agentShortName) {
        return "kingdom.tasks." + agentShortName;
    }

    private TopicNames() {
    }
}
