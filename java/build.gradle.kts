plugins {
    alias(libs.plugins.spring.boot) apply false
    alias(libs.plugins.spring.dependency.management) apply false
    alias(libs.plugins.jsonschema2pojo) apply false
}

// subprojects 블록 안에서는 버전 카탈로그(libs)에 접근할 수 없어서 여기서 미리 꺼내 둬요
val springBootVersion = libs.versions.spring.boot.get()

subprojects {
    apply(plugin = "java")
    apply(plugin = "io.spring.dependency-management")

    group = "com.kingdom"
    version = "0.1.0"

    repositories {
        mavenCentral()
    }

    extensions.configure<JavaPluginExtension> {
        toolchain {
            languageVersion.set(JavaLanguageVersion.of(25))
        }
    }

    // 모든 모듈이 Spring Boot BOM으로 버전을 맞춰요 (Kafka, Jackson, JUnit 등)
    extensions.configure<io.spring.gradle.dependencymanagement.dsl.DependencyManagementExtension> {
        imports {
            mavenBom("org.springframework.boot:spring-boot-dependencies:$springBootVersion")
        }
    }

    tasks.withType<Test> {
        useJUnitPlatform()
        // contracts/ 폴더 위치를 테스트에 알려줘요 (topics.yaml 일치 검사, 샘플 메시지 검증 등)
        val contractsDir = rootProject.projectDir.resolve("../contracts")
        systemProperty("kingdom.contracts.dir", contractsDir.canonicalPath)
        // contracts/ 가 바뀌면 테스트를 다시 돌려요 (안 그러면 Gradle 이 "변경 없음"으로 보고 건너뛰어요)
        inputs.dir(contractsDir).withPathSensitivity(PathSensitivity.RELATIVE)
    }
}
