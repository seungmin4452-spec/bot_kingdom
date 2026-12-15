plugins {
    alias(libs.plugins.spring.boot) apply false
    alias(libs.plugins.spring.dependency.management) apply false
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
        // contracts/ 폴더 위치를 테스트에 알려줘요 (topics.yaml 일치 검사 등)
        systemProperty("kingdom.contracts.dir", rootProject.projectDir.resolve("../contracts").canonicalPath)
    }
}
