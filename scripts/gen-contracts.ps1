# contracts/schemas 의 JSON Schema 로 코드를 생성해요.
# 스키마를 고친 뒤 저장소 루트에서 실행:  .\scripts\gen-contracts.ps1
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$schemas = Join-Path $root "contracts\schemas"
$pyOut = Join-Path $root "python\packages\kingdom-common\src\kingdom_common\models"

Write-Host "Python Pydantic 모델 생성 → $pyOut"
Push-Location (Join-Path $root "python")
try {
    uv run datamodel-codegen `
        --input $schemas `
        --input-file-type jsonschema `
        --output $pyOut `
        --output-model-type pydantic_v2.BaseModel `
        --use-standard-collections `
        --use-union-operator `
        --target-python-version 3.14 `
        --disable-timestamp
    if ($LASTEXITCODE -ne 0) { throw "datamodel-codegen 실패" }
}
finally {
    Pop-Location
}

Write-Host "Java 클래스 생성 → java/contracts-java/build/generated-sources/js2p (Gradle 빌드 때도 자동으로 만들어져요)"
Push-Location (Join-Path $root "java")
try {
    .\gradlew.bat :contracts-java:generateJsonSchema2Pojo -q
    if ($LASTEXITCODE -ne 0) { throw "Java 코드 생성 실패 (JAVA_HOME 이 JDK 25 인지 확인하세요)" }
}
finally {
    Pop-Location
}

Write-Host "완료"
