# 🧩 광고 삽입

- Programmers ID: 72414
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/72414
- Level: 3
- Source: 2021 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 09
- Prerequisites: Level 3 28 차이 배열, 문자열 나누기, f-string
- Core concepts: 초 단위 차이 배열, 고정 길이 슬라이딩 윈도우

## 🎯 이 문제에서 배우는 것

시각을 초 단위 칸으로 바꾸고 차이 배열과 슬라이딩 윈도우로 가장 많이 겹치는 구간을 찾습니다.

## 🔎 문제 핵심

동영상 길이 play_time과 광고 길이 adv_time이 "HH:MM:SS" 문자열로 주어집니다. logs의 각 원소는 시청자 한 명이 본 구간 "시작-끝"입니다. 광고를 어느 시각에 시작해야 광고 구간과 시청 구간이 겹치는 시간의 합이 가장 커지는지 구합니다. 같은 값이 여러 개면 가장 빠른 시각을 "HH:MM:SS"로 돌려줍니다.

## 💭 먼저 생각해 보기

동영상은 최대 100시간, 곧 36만 초입니다. 초마다 "이 1초 동안 몇 명이 보고 있었나"를 알면, 광고 구간의 겹친 시간 합은 그 칸들의 합입니다. 시청 기록이 30만 개일 때 초마다 사람 수를 빠르게 구하는 방법은 무엇일까요?

## 🧪 예제 이해하기

동영상 10초, 광고 3초, 시청 기록이 1–5초, 4–9초, 6–8초입니다. 칸 t는 t초부터 t + 1초까지의 1초입니다.

```text
칸        0 1 2 3 4 5 6 7 8 9
시청자 수 0 1 1 1 2 1 2 2 1 0
```

길이 3인 창을 밀어 보면 4초, 5초, 6초에 시작하는 창의 합이 모두 5로 가장 큽니다. 4–6번 칸은 2 + 1 + 2 = 5입니다. 그중 가장 빠른 4초를 골라 "00:00:04"가 답입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

1. 시청 시작 칸에 +1, 끝 칸에 -1을 적고 누적합을 구하면 칸마다 시청자 수가 됩니다.
2. 처음 adv칸의 합을 구한 뒤, 창을 한 칸씩 밀 때 새로 들어온 칸을 더하고 빠진 칸을 뺍니다.
3. 합이 더 클 때만 시작 시각을 바꾸면 같은 값 중 가장 빠른 시각이 남습니다.

### 🐍 Python 코드

```python
def to_seconds(text):
    hours, minutes, seconds = map(int, text.split(":"))
    return hours * 3600 + minutes * 60 + seconds


def to_text(total):
    hours = total // 3600
    minutes = total % 3600 // 60
    seconds = total % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def solution(play_time, adv_time, logs):
    play = to_seconds(play_time)
    adv = to_seconds(adv_time)

    viewers = [0] * (play + 1)
    for log in logs:
        start_text, end_text = log.split("-")
        viewers[to_seconds(start_text)] += 1
        viewers[to_seconds(end_text)] -= 1
    for second in range(1, play + 1):
        viewers[second] += viewers[second - 1]

    window = sum(viewers[:adv])
    best = window
    best_start = 0
    for start in range(1, play - adv + 1):
        window += viewers[start + adv - 1] - viewers[start - 1]
        if window > best:
            best = window
            best_start = start

    return to_text(best_start)
```

### 📖 코드 해설

to_seconds는 "01:02:03"을 ":"로 나누고 정수로 바꿔 초로 계산합니다. to_text의 `{hours:02d}`는 두 자리 정수로 쓰고 빈자리를 0으로 채우라는 뜻입니다. 시간이 99를 넘지 않으므로 두 자리로 충분합니다.

시청 구간 "a-b"는 칸 a부터 칸 b - 1까지입니다. 그래서 b칸에 -1을 적습니다. 누적합을 구하면 viewers[t]는 칸 t의 시청자 수가 됩니다.

광고를 start에 시작하면 칸 start부터 start + adv - 1까지를 덮습니다. 창을 한 칸 밀 때 칸 start - 1이 빠지고 칸 start + adv - 1이 들어옵니다. 광고가 동영상 끝을 넘을 수 없으므로 start는 play - adv까지입니다.

### ⏱️ 시간 복잡도

동영상 길이(초)를 P, 기록 수를 L이라 합니다. 기록 표시가 O(L), 누적합과 창 밀기가 O(P)라 전체 O(L + P)입니다.

### 💾 공간 복잡도

viewers 리스트가 O(P)입니다. 처음 창의 합을 구할 때 슬라이싱으로 길이 adv인 리스트를 한 번 더 만듭니다.

## ⚠️ 실수하기 쉬운 점

- 겹친 시간의 합은 최대 30만 × 36만 정도로 커집니다. Python 정수는 자동으로 커지지만 다른 언어에서는 64비트 정수가 필요합니다.
- 끝 시각 칸까지 시청자로 세면 1초씩 더 많이 셉니다.
- 같은 합일 때 시작 시각을 바꾸면 가장 빠른 시각이 아니게 됩니다.

## ✅ 배운 것

시간을 칸으로 바꾸면 겹친 시간 문제는 "칸 값의 합" 문제가 되고 차이 배열과 슬라이딩 윈도우로 선형 시간에 풀립니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 광고 길이와 동영상 길이가 같을 때 "00:00:00"이 나오는지 확인하기

## 🚀 이어 풀어 볼 문제

- [파괴되지 않은 건물](https://school.programmers.co.kr/learn/courses/30/lessons/92344) (`92344`) — 2차원 차이 배열을 복습합니다.
- [\[1차\] 추석 트래픽](https://school.programmers.co.kr/learn/courses/30/lessons/17676) (`17676`) — 시간 구간이 겹치는 정도를 세는 다른 문제입니다.
