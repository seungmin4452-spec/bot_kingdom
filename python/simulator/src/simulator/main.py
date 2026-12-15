"""가짜 결제 서비스. app.logs 에 로그를 계속 발행하고, 명령으로 장애를 주입해요.

실행 (python 폴더에서):  uv run simulator
"""


def main() -> None:
    # TODO(Phase 6):
    #   - 초당 N건의 결제 로그(log-event.schema.json) 발행, 키 = service
    #   - 장애 모드: 특정 pg_provider 의 PG_TIMEOUT 비율 급증
    #   - metrics.payment_minutely 에도 1분 단위 집계 기록
    #   - 알림 폭주를 막기 위한 쿨다운 고려
    raise NotImplementedError


if __name__ == "__main__":
    main()
