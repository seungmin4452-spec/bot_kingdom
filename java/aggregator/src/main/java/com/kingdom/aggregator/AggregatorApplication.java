package com.kingdom.aggregator;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/**
 * 집계기. app.logs 를 1분 윈도우로 집계해 에러율이 임계치를 넘으면 kingdom.alerts 에 발행해요.
 *
 * TODO(Phase 6): config 패키지에 @EnableKafkaStreams 를 붙이고 topology/ErrorRateTopology 를 구현하세요.
 * 토폴로지가 비어 있는 상태로 @EnableKafkaStreams 를 켜면 시작할 때 에러가 나요.
 */
@SpringBootApplication
public class AggregatorApplication {

    public static void main(String[] args) {
        SpringApplication.run(AggregatorApplication.class, args);
    }
}
