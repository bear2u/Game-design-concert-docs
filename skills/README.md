# 게임 기획 스킬

「게임 디자인의 기초」 20강을 실제 게임 개발 전과 후에 쓸 수 있게 옮긴 Claude Code 스킬 8개입니다. 질문을 주고받으며 게임 저장소의 `design/` 폴더에 기획 문서를 쌓습니다.

| 시점 | 스킬 | 답하는 질문 | 근거 강의 | 결과 문서 |
| --- | --- | --- | --- | --- |
| 언제나 | [`gamedesign`](gamedesign/SKILL.md) (허브) | 지금 뭘 해야 하지? | 2, 11 | `README.md` |
| 개발 전 | [`gamedesign-01-concept`](gamedesign-01-concept/SKILL.md) | 어떤 경험을 누구에게 주나? | 1, 4, 6, 8, 11 | `concept.md` |
| 개발 전 | [`gamedesign-02-rules`](gamedesign-02-rules/SKILL.md) | 규칙에 빠진 것이 없나? | 3, 5, 12 | `rules.md` |
| 개발 전 | [`gamedesign-03-prototype`](gamedesign-03-prototype/SKILL.md) | 만들기 전에 재미를 확인할 수 있나? | 2, 4, 12 | `prototype.md` |
| 개발 중 | [`gamedesign-04-decisions`](gamedesign-04-decisions/SKILL.md) | 선택이 의미 있나? 지루하거나 벅차지 않나? | 7, 16 | `decisions.md`, `balance.md` |
| 개발 중 (선택) | [`gamedesign-05-story`](gamedesign-05-story/SKILL.md) | 이야기와 플레이가 맞물리나? | 9, 10 | `story.md` |
| 개발 중·후 | [`gamedesign-06-playtest`](gamedesign-06-playtest/SKILL.md) | 누구와 무엇을 시험하나? | 12~15 | `playtests/` |
| 개발 후 | [`gamedesign-07-review`](gamedesign-07-review/SKILL.md) | 왜 재미없지? 뭘 고치지? | 5, 17~19 | `review.md` |

## 설치

저장소를 받은 뒤 루트에서 실행하세요. 8개를 함께 설치해야 합니다. 작업 스킬이 `gamedesign/references/`의 공통 규칙을 읽기 때문입니다. 같은 이름의 폴더가 이미 있으면 건너뜁니다.

```bash
mkdir -p ~/.claude/skills
for s in skills/gamedesign*/; do
  n=$(basename "$s")
  [ -e ~/.claude/skills/"$n" ] && echo "건너뜀: $n" || cp -R "$s" ~/.claude/skills/"$n"
done
```

## 쓰는 법

게임 저장소에서 Claude Code를 열고 말하면 됩니다.

- 만들기 전: "게임 기획 시작", "종이로 먼저 시험해 보고 싶어"
- 만드는 중: "다들 이 무기만 써", "테스트 계획 세워 줘"
- 만든 뒤: "중반이 지루하대. 왜 그럴까?", "만든 게임 점검해 줘"

## 원칙

- 한 번에 한 가지만 묻고, 한 번에 하나만 바꿉니다.
- AI는 규칙의 구멍과 숫자를 살피고, 재미는 사람의 플레이로 확인합니다.
- 관찰, 계산, 가정을 구분해 적습니다.

바탕이 된 강의는 2009년에 보드게임 중심으로 쓰였습니다. 과금, 라이브 운영, 지표 분석은 다루지 않습니다.

## 밸런스 계산 도구

`gamedesign-04-decisions/scripts/balance.py`는 Python 3 표준 라이브러리만 씁니다. 테스트는 이렇게 돌립니다.

```bash
cd skills/gamedesign-04-decisions/scripts && python3 -m unittest test_balance
```

## 출처

Ian Schreiber, [Game Design Concepts](https://gamedesignconcepts.wordpress.com/)(2009)의 [한국어판](https://github.com/bear2u/Game-design-concert-docs)을 요약하고 작업 절차로 각색했습니다. 디지털 게임 코드 읽기, 근거 표시, 승률 구간 계산, 통과 조건 등은 새로 더한 내용입니다. 원저자가 검토하거나 승인한 것은 아닙니다. [CC BY 3.0 US](https://creativecommons.org/licenses/by/3.0/us/)를 따릅니다. 자세한 내용은 [NOTICE.md](../NOTICE.md)에 있습니다.
