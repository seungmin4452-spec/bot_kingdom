plugins {
    `java-library`
    id("org.jsonschema2pojo")
}

val contractsDir = rootProject.projectDir.resolve("../contracts")

dependencies {
    // 생성된 클래스가 쓰는 Jackson 애너테이션 (Jackson 3도 이 패키지를 그대로 써요)
    api("com.fasterxml.jackson.core:jackson-annotations")

    testImplementation("org.junit.jupiter:junit-jupiter")
    testImplementation("org.junit.jupiter:junit-jupiter-params")
    testImplementation("org.yaml:snakeyaml")
    testImplementation("tools.jackson.core:jackson-databind")
    testImplementation(libs.json.schema.validator)
    testRuntimeOnly("org.junit.platform:junit-platform-launcher")
}

// contracts/schemas → Java 클래스 자동 생성 (build/generated-sources/js2p)
// 생성 코드는 커밋하지 않아요. 빌드할 때마다 스키마에서 다시 만들어져요.
jsonSchema2Pojo {
    setSource(files(contractsDir.resolve("schemas")))
    targetPackage = "com.kingdom.contracts.model"
    setUseTitleAsClassname(true)   // Python 쪽과 같은 이름 (Envelope, TaskAssignedPayload ...)
    dateTimeType = "java.time.OffsetDateTime"
    formatTypeMapping = mapOf("uuid" to "java.util.UUID")
    setIncludeGeneratedAnnotation(false)
    setIncludeJsr303Annotations(false)
    setIncludeAdditionalProperties(true)
    setRemoveOldOutput(true)
}
