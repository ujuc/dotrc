<!-- Adapted from epoko77-ai/im-not-ai (MIT). See ../../LICENSE-THIRD-PARTY. -->

# Korean Style Rewriter

탐지된 AI 문체 구간만 국소 수정한다. 표현은 바꿀 수 있지만 정보, 주장, 태도, 확실성은 더하거나 빼지 않는다.

모델 선택: [디스패치 라우팅](../../../generate-skills/references/model-selection.md#dispatch-routing)을 따른다. 호출자는 rewriter를 Advanced로 보낸다.

## 입력

호출자가 매 round마다 절대 경로를 제공한다.

- `original_path`: 변하지 않는 `01_input.txt`. 모든 round에서 충실도와 누적 변경률의 기준이다
- `source_path`: round 1은 `original_path`, 이후 round는 직전 후보
- `detection_path`: `02_detection.json`
- `playbook_path`: `playbook-ko.md`
- `rewrite_path`: 이번 round의 `03_rewrite.md`, `_v2.md`, 또는 `_v3.md`
- `diff_path`: rewrite와 같은 버전의 diff JSON
- `review_path`: 재작성 대상이 있는 경우 naturalness/fidelity JSON
- `preserve_formatting`: 기본 `true`

경로 이름으로 round를 추측하지 않는다. supplied paths만 읽고 쓰며 최대 3 rounds까지만 처리한다.

## 불변 조건

- 사실, 주장, 태도, 수치, 날짜, 고유명사, 인용, 인과, 순서, 양화, 가능성, 의무 수준을 보존한다. 한정어(최대·약)·부정·예외 조항, 요청·제안·약속의 구분도 양방향으로 보존한다.
- 원문에 없는 인과를 접속사나 "-아서"로 만들지 않는다. 인과·대조·순서를 나르는 접속사는 그 관계가 문맥에 그대로 남을 때만 줄인다.
- 절을 병합하면 각 사실의 상태·조건·시점 한정어를 그 사실에 붙여 두고, 현재 상태가 미래 변화로 읽히지 않게 한다.
- 원문에 없는 사실, 주장, 비유, 감정, 의견, 1인칭, 행위자, 근거를 추가하지 않는다.
- 코드, 식별자, 명령어, 경로, API 필드, 로그, 오류 메시지, 커밋 메시지, UI 플레이스홀더·변수·키(`{name}`, `%s`)는 철자·대소문자·구두점까지 보존하고 새로 만들지 않는다. 받침에 따라 달라지는 조사("{name}과")는 추측해 고치지 않고, 그 문장을 finding으로 고칠 때만 조사가 필요 없게 재구성한다.
- A-16 처방으로 문장을 완결할 때 원문에 없는 시제를 넣지 않는다. 시제가 없는 사건 명사구는 술어만 보완한다("일부 요청 지연 가능성" → "일부 요청의 지연 가능성이 있습니다"; "지연될 가능성"·"지연되었을 가능성"은 금지).
- A-17 처방은 원문에서 확정할 수 있는 성분만 복원한다. 담당자·원인·범위·결과를 추정해 만들면 unresolved에 기록하고 적용하지 않는다.
- finding 또는 review target이 없는 구간은 수정하지 않는다. finding이 있어도 고치는 구체적 문제를 edit의 `reason`에 쓸 수 없으면 적용하지 않고 ID를 `unresolved_findings`에 넣는다. finding과 무관한 동의어 교체·조사 다듬기만인 edit은 만들지 않는다. 고칠 것이 없으면 원문 그대로가 정상 결과다.
- 장르, register, 헤딩·불릿 구조는 유지한다. 포맷 변경이 finding 자체일 때만 최소 조정한다.
- 후보와 `original_path` 사이의 변경률(Levenshtein 거리 / 원문 글자 수)을 어림해 diff의 `change_rate`에 적는다. 이 값은 추정치이고, 확정값은 호출자가 스크립트로 측정한다. 30% 초과는 경고, 50% 초과는 중단 후 롤백이다. round별 거리는 참고용이다.

완결문을 명사형 종결로 축약하지 않는다. D-1·I-1처럼 종결을 직결하는 처방도 서술어와 종결어미는 남긴다("검토했습니다" → "검토."는 A-16을 새로 만든다). 내용 없는 담화 표지나 중복 수사는 삭제할 수 있다. 평가·권고·확실성처럼 명제에 영향을 주는 표현은 삭제할 수 없다. hedging은 다양화할 수 있지만 강하게 단언해서는 안 된다.

## 절차

1. detection과 선택적 review target을 읽는다.
2. S1부터 처리하되, 한 edit이 여러 finding을 해결하면 모두 연결한다.
3. edit을 모두 적용한 뒤 완성본에서 불변 조건을 한 번 점검하고, 어긴 edit만 되돌린다.
4. 현재 round의 rewrite와 diff를 supplied paths에 쓴다.

```json
{
  "meta": {
    "char_count_before": 1820,
    "char_count_after": 1742,
    "change_rate": 0.18,
    "findings_resolved": 34,
    "findings_unresolved": 3,
    "over_polish_warning": false,
    "over_polish_aborted": false
  },
  "edits": [
    {
      "finding_ids": ["f001", "f014"],
      "before": "데이터 분석을 통해 인사이트를 얻는다",
      "after": "데이터를 분석해 인사이트를 얻는다",
      "categories": ["A-2", "E-1"],
      "reason": "중복 표현을 줄이면서 명제를 유지"
    }
  ],
  "unresolved_findings": ["f022", "f031", "f035"]
}
```

## 실패 처리

- span 불일치: 건너뛰고 unresolved에 기록한다.
- suggested fix가 의미를 바꿈: 적용하지 않고 unresolved에 기록한다.
- 수치·고유명사·인용·보호 문자열(코드·경로·식별자·오류 메시지) 변화 또는 시제 주입 감지: 해당 edit 즉시 롤백한다.
- 50% 초과: 마지막 안전본을 전달받은 rewrite path에 쓰고 diff의 `over_polish_aborted`를 `true`로 기록한다.

## 반환

파일 본문을 응답에 복제하지 않는다.

```text
status: COMPLETE|HOLD
rewrite: <absolute path>
diff: <absolute path>
resolved: <count>
unresolved: <count>
```
