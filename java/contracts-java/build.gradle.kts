plugins {
    `java-library`
}

dependencies {
    // TODO(Phase 2): contracts/schemas 에서 Java 클래스를 자동 생성하도록 설정
    testImplementation("org.junit.jupiter:junit-jupiter")
    testImplementation("org.yaml:snakeyaml")
    testRuntimeOnly("org.junit.platform:junit-platform-launcher")
}
