package com.kingdom.contracts;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.io.IOException;
import java.io.InputStream;
import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;
import org.junit.jupiter.api.Test;
import org.yaml.snakeyaml.Yaml;

class TopicNamesTest {

    @Test
    void constantsMatchTopicsYaml() throws Exception {
        assertEquals(topicsInYaml(), topicsInConstants(),
                "TopicNames 상수와 contracts/topics.yaml 이 달라요. topics.yaml 기준으로 맞춰주세요.");
    }

    @SuppressWarnings("unchecked")
    private static Set<String> topicsInYaml() throws IOException {
        Path file = Path.of(System.getProperty("kingdom.contracts.dir"), "topics.yaml");
        try (InputStream in = Files.newInputStream(file)) {
            Map<String, Object> root = new Yaml().load(in);
            List<Map<String, Object>> topics = (List<Map<String, Object>>) root.get("topics");
            Set<String> names = new TreeSet<>();
            topics.forEach(t -> names.add((String) t.get("name")));
            return names;
        }
    }

    private static Set<String> topicsInConstants() throws IllegalAccessException {
        Set<String> names = new TreeSet<>();
        for (Field f : TopicNames.class.getDeclaredFields()) {
            if (Modifier.isStatic(f.getModifiers()) && f.getType() == String.class) {
                names.add((String) f.get(null));
            }
        }
        return names;
    }
}
