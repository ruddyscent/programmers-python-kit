# 🧩 도둑질

- Programmers ID: 42897
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/42897
- Level: 4
- Source: 코딩테스트 고득점 Kit 동적계획법(Dynamic Programming)
- Stage: Level 4 Core 22
- Prerequisites: Level 3 25 스티커 모으기(2)
- Core concepts: 고르거나 건너뛰기 DP, 원형을 두 직선으로 나누기, 변수 두 개로 공간 줄이기

## 🎯 이 문제에서 배우는 것

이웃한 둘을 함께 고를 수 없는 DP를 원형에 적용하고 지난 두 상태만 기억해 메모리를 O(1)로 줄입니다.

## 🔎 문제 핵심

집들이 동그랗게 놓여 있고 money[i]는 i번 집의 돈입니다. 이웃한 두 집을 함께 털면 경보가 울립니다. 첫 집과 마지막 집도 이웃입니다. 훔칠 수 있는 돈의 최댓값을 구합니다. 집은 최대 100만 채입니다.

## 💭 먼저 생각해 보기

원형이라 첫 집을 털면 마지막 집을 못 텁니다. "첫 집을 쓰지 않는 경우"와 "마지막 집을 쓰지 않는 경우"로 나누면 각각은 한 줄로 늘어선 집이 됩니다. 한 줄일 때는 집마다 "털었다"와 "안 털었다" 두 상태만 알면 되지 않을까요?

## 🧪 예제 이해하기

money = [3, 1, 4, 2, 5]입니다.

```text
마지막 집 제외  [3, 1, 4, 2]   3 + 4 = 7
첫 집 제외      [1, 4, 2, 5]   4 + 5 = 9
```

더 큰 9가 답입니다. 3 + 4 + 5 = 12는 첫 집(3)과 마지막 집(5)이 이웃이라 안 됩니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

한 줄의 집을 앞에서부터 보며 두 값을 갱신합니다.

- take_last: 지금 집을 턴 경우의 최댓값 = 앞 집을 안 턴 최댓값 + 지금 집의 돈
- skip_last: 지금 집을 안 턴 경우의 최댓값 = 앞 집까지의 두 값 중 큰 값

원형은 [0, n - 1) 구간과 [1, n) 구간 두 번 계산해 큰 값을 고릅니다.

### 🐍 Python 코드

```python
def best_in_line(money, start, end):
    skip_last = 0
    take_last = 0
    for index in range(start, end):
        new_take = skip_last + money[index]
        new_skip = max(skip_last, take_last)
        take_last = new_take
        skip_last = new_skip
    return max(skip_last, take_last)


def solution(money):
    n = len(money)
    without_last = best_in_line(money, 0, n - 1)
    without_first = best_in_line(money, 1, n)
    return max(without_last, without_first)
```

### 📖 코드 해설

new_take와 new_skip을 먼저 계산한 뒤 한꺼번에 바꿉니다. take_last를 먼저 바꾸면 new_skip을 계산할 때 이미 바뀐 값을 쓰게 되기 때문입니다.

best_in_line은 리스트를 자르지 않고 start와 end 번호로 구간을 정합니다. money[:-1]처럼 슬라이싱하면 100만 칸짜리 복사본이 생깁니다.

```text
집        1   4   2   5
take      1   4   3   9
skip      0   1   4   4
```

### ⏱️ 시간 복잡도

집 수를 N이라 합니다. 한 줄 계산이 O(N)이고 두 번 하므로 O(N)입니다.

### 💾 공간 복잡도

변수 몇 개만 쓰므로 O(1)입니다.

## ⚠️ 실수하기 쉬운 점

- 원형을 무시하고 한 줄로만 계산하면 첫 집과 마지막 집을 함께 고를 수 있습니다.
- 두 상태를 순서대로 덮어쓰면 갱신 중인 값을 잘못 씁니다.
- 집이 100만 채라 재귀로 쓰면 재귀 한도를 넘습니다.

## ✅ 배운 것

원형 조건은 "양 끝 중 하나를 빼는" 두 직선 문제로 나누고 DP가 바로 앞 상태만 쓴다면 변수 두 개로 충분합니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 집이 3채일 때를 손으로 확인하기

## 🚀 이어 풀어 볼 문제

- [스티커 모으기(2)](https://school.programmers.co.kr/learn/courses/30/lessons/12971) (`12971`) — 같은 원형 DP를 리스트로 푼 풀이와 비교합니다.
- [땅따먹기](https://school.programmers.co.kr/learn/courses/30/lessons/12913) (`12913`) — 바로 앞 줄만 기억하는 DP를 복습합니다.
