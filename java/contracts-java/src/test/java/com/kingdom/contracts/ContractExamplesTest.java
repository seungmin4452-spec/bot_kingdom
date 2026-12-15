package com.kingdom.contracts;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.kingdom.contracts.model.AgentRegistration;
import com.kingdom.contracts.model.Alert;
import com.kingdom.contracts.model.Envelope;
import com.kingdom.contracts.model.LogEvent;
import com.kingdom.contracts.model.TaskAssignedPayload;
import com.kingdom.contracts.model.TaskResultPayload;
import com.networknt.schema.Error;
import com.networknt.schema.Schema;
import com.networknt.schema.SchemaLocation;
import com.networknt.schema.SchemaRegistry;
import com.networknt.schema.SpecificationVersion;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.OffsetDateTime;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.stream.Stream;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.Arguments;
import org.junit.jupiter.params.provider.MethodSource;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

/**
 * contracts/ 의 샘플 메시지로 계약을 검증해요. Python 쪽 test_contract_examples.py 와 같은 샘플을 써요.
 *
 * <ul>
 *   <li>정상 샘플: JSON Schema 검증 통과 + 생성된 Java 클래스로 읽기 + 다시 써도 검증 통과</li>
 *   <li>잘못된 샘플(examples/invalid): JSON Schema 검증에서 반드시 거부</li>
 * </ul>
 */
class ContractExamplesTest {

    private static final String ID_BASE = "https://bot-kingdom.local/schemas/";
    private static final Path CONTRACTS = Path.of(System.getProperty("kingdom.contracts.dir"));
    private static final JsonMapper JSON = JsonMapper.builder().build();
    private static final SchemaRegistry REGISTRY = SchemaRegistry.withDefaultDialect(
            SpecificationVersion.DRAFT_2020_12, builder -> builder.schemas(loadSchemas()));

    // ---------- 정상 샘플 ----------

    static Stream<Arguments> validExamples() {
        return Stream.of(
                Arguments.of("task-assigned.json", "envelope", Envelope.class),
                Arguments.of("task-result.json", "envelope", Envelope.class),
                Arguments.of("alert.json", "alert", Alert.class),
                Arguments.of("agent-registration.json", "agent-registration", AgentRegistration.class),
                Arguments.of("log-event.json", "log-event", LogEvent.class));
    }

    @ParameterizedTest(name = "{0}")
    @MethodSource("validExamples")
    void validExamplePassesSchemaAndRoundTrips(String file, String schema, Class<?> modelType) {
        JsonNode original = readJson(CONTRACTS.resolve("examples").resolve(file));
        assertNoErrors(schema, original, file);

        // 생성된 클래스로 읽고 다시 JSON 으로 써도 여전히 계약을 지키는지 (Java 가 보내는 메시지도 유효한지)
        Object model = JSON.treeToValue(original, modelType);
        JsonNode rewritten = JSON.valueToTree(model);
        assertNoErrors(schema, rewritten, file + " (Java 직렬화 후)");
    }

    @Test
    void envelopePayloadConvertsToTypedPayload() {
        Envelope assigned = JSON.treeToValue(
                readJson(CONTRACTS.resolve("examples/task-assigned.json")), Envelope.class);
        assertEquals(Envelope.Type.TASK_ASSIGNED, assigned.getType());
        TaskAssignedPayload task = JSON.convertValue(assigned.getPayload(), TaskAssignedPayload.class);
        assertTrue(task.getInstruction().contains("payment-api"));

        Envelope result = JSON.treeToValue(
                readJson(CONTRACTS.resolve("examples/task-result.json")), Envelope.class);
        TaskResultPayload payload = JSON.convertValue(result.getPayload(), TaskResultPayload.class);
        assertEquals(TaskResultPayload.Status.SUCCESS, payload.getStatus());
        assertEquals(340, payload.getUsage().getOutputTokens());
    }

    @Test
    void messageBuiltInJavaIsValid() {
        TaskAssignedPayload payload = new TaskAssignedPayload();
        payload.setInstruction("최근 15분 에러율 조회");

        Envelope envelope = new Envelope();
        envelope.setMessageId(UUID.randomUUID());
        envelope.setRequestId("req-java-1");
        envelope.setTaskId("task-java-1");
        envelope.setType(Envelope.Type.TASK_ASSIGNED);
        envelope.setAgent("data-bot");
        envelope.setCreatedAt(OffsetDateTime.now());
        envelope.setPayload(JSON.convertValue(payload, Map.class));

        assertNoErrors("envelope", JSON.valueToTree(envelope), "Java 에서 만든 메시지");
    }

    // ---------- 잘못된 샘플 ----------

    static Stream<Path> invalidExamples() throws IOException {
        return Files.list(CONTRACTS.resolve("examples/invalid"))
                .filter(p -> p.toString().endsWith(".json"))
                .sorted();
    }

    @ParameterizedTest(name = "{0}")
    @MethodSource("invalidExamples")
    void invalidExampleIsRejected(Path file) {
        String name = file.getFileName().toString();
        String schema = name.substring(0, name.indexOf("--"));
        List<Error> errors = validate(schema, readJson(file));
        assertFalse(errors.isEmpty(), name + " 은(는) 거부돼야 하는데 검증을 통과했어요");
        System.out.println(name + " → " + errors);
    }

    // ---------- 도우미 ----------

    private static void assertNoErrors(String schema, JsonNode node, String label) {
        List<Error> errors = validate(schema, node);
        assertTrue(errors.isEmpty(), label + " 검증 실패: " + errors);
    }

    private static List<Error> validate(String schemaName, JsonNode node) {
        Schema schema = REGISTRY.getSchema(SchemaLocation.of(ID_BASE + schemaName + ".schema.json"));
        // 2020-12 에서 format(uuid, date-time)은 기본이 '참고용'이라, 실제로 검사하도록 켜요
        return schema.validate(node, ctx -> ctx.executionConfig(c -> c.formatAssertionsEnabled(true)));
    }

    private static Map<String, String> loadSchemas() {
        Map<String, String> schemas = new HashMap<>();
        try (Stream<Path> files = Files.list(CONTRACTS.resolve("schemas"))) {
            files.filter(p -> p.toString().endsWith(".schema.json"))
                    .forEach(p -> schemas.put(ID_BASE + p.getFileName(), readString(p)));
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
        return schemas;
    }

    private static JsonNode readJson(Path file) {
        return JSON.readTree(readString(file));
    }

    private static String readString(Path file) {
        try {
            return Files.readString(file);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
