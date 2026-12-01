# mise 설정

`~/.config/mise/config.toml`은 이 저장소에서 관리하지 않는다(`[env]`에 API 키가 있음). 새 머신에서는 아래를 직접 적용한다.

## `minimum_release_age`

새로 배포된 버전을 일정 시간 동안 설치하지 않는 공급망 방어 설정. 기본값은 `24h`이고, 여기서는 `6h`로 줄여 쓴다.

```sh
mise settings set minimum_release_age 6h
```

`~/.config/mise/config.toml`에 다음이 추가된다.

```toml
[settings]
minimum_release_age = "6h"
```

- 확인: `mise settings get minimum_release_age` → `6h`
- 되돌리기: `mise settings unset minimum_release_age` (기본값 `24h`로 복귀)
- 모든 backend와 `mise self-update`에 적용된다. `latest`나 `node@22`처럼 범위를 지정한 요청에만 걸리고, 정확한 버전과 `mise.lock`에 기록된 버전은 걸리지 않는다.
- 버전 목록 캐시도 `minimum_release_age - 1h`(여기서는 5시간)만 유지된다.
- 참고: <https://mise.jdx.dev/configuration/settings.html#minimum_release_age>
