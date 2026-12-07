# 🧩 억억단을 외우자

- Programmers ID: 138475
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/138475
- Level: 3
- Source: 연습문제
- Stage: Level 4 Core 08
- Prerequisites: 약수, 리스트 인덱스, range의 간격
- Core concepts: 약수 개수 체, 뒤에서부터 최댓값 미리 계산

## 🎯 이 문제에서 배우는 것

수마다 약수를 따로 구하지 않고 배수를 표시하는 체 방법으로 모든 약수 개수를 한꺼번에 셉니다. 질문이 많을 때는 답을 미리 계산해 두는 방법도 배웁니다.

## 🔎 문제 핵심

곱셈표에서 i × j가 들어 있는 칸 수는 그 수의 약수 개수와 같습니다. e 이하의 수만 봅니다. starts의 각 s마다 s 이상 e 이하인 수 중 곱셈표에 가장 많이 나오는 수를 구합니다. 여러 개면 가장 작은 수를 고릅니다.

## 💭 먼저 생각해 보기

12가 곱셈표에 나오는 칸은 1 × 12, 2 × 6, 3 × 4, 4 × 3, 6 × 2, 12 × 1로 6칸이고 12의 약수도 6개입니다. e가 500만이고 질문이 10만 개면, 질문마다 범위 전체를 훑을 수는 없습니다. 어떤 값을 미리 저장해 두면 질문 하나에 바로 답할 수 있을까요?

## 🧪 예제 이해하기

e = 10입니다.

```text
수        1 2 3 4 5 6 7 8 9 10
약수 개수 1 2 2 3 2 4 2 4 3 4
```

s = 2이면 2부터 10까지 중 4번 나오는 6, 8, 10이 가장 많고 그중 가장 작은 6이 답입니다. s = 9이면 9(3번)와 10(4번) 중 10이 답입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

작은 수 small을 1부터 √e까지 늘리며 small × small, small × (small + 1), ...에 약수를 표시합니다. small × small은 약수 쌍이 같은 수라서 1을, 나머지는 small과 짝을 함께 세어 2를 더합니다.

그다음 e부터 1까지 거꾸로 내려오며 "이 수부터 e까지 중 가장 많이 나오는 수"를 best_from에 저장합니다. 개수가 같으면 더 작은 수로 바꿔야 하므로 >=로 비교합니다.

### 🐍 Python 코드

```python
from math import isqrt


def solution(e, starts):
    counts = [0] * (e + 1)
    for small in range(1, isqrt(e) + 1):
        counts[small * small] += 1
        for value in range(small * (small + 1), e + 1, small):
            counts[value] += 2

    best_from = [0] * (e + 1)
    best = e
    for value in range(e, 0, -1):
        if counts[value] >= counts[best]:
            best = value
        best_from[value] = best

    answer = []
    for start in starts:
        answer.append(best_from[start])
    return answer
```

### 📖 코드 해설

isqrt(e)는 e의 제곱근을 넘지 않는 가장 큰 정수입니다. value가 small의 배수이고 value가 small × small보다 크면, small과 value // small은 서로 다른 약수 쌍입니다. 그래서 한 번에 2를 더합니다. small보다 큰 약수 쪽은 따로 돌지 않아도 이미 세어졌습니다.

```text
small = 2   4에 1   6, 8, 10에 2씩
small = 3   9에 1   (12는 e보다 커서 없음)
```

best_from을 뒤에서부터 채우면 best_from[s]가 곧 s에 대한 답입니다. 질문마다 리스트에서 값을 하나 꺼내기만 하면 됩니다.

### ⏱️ 시간 복잡도

체는 small마다 e / small번 돌고 small은 √e까지이므로 약 e × (ln √e)번입니다. 거꾸로 채우기가 O(e), 질문 처리가 O(Q)라 전체 O(e log e + Q)입니다. Q는 질문 수입니다. e가 500만이면 체가 가장 오래 걸립니다.

### 💾 공간 복잡도

counts와 best_from이 O(e), 반환 리스트가 O(Q)입니다.

## ⚠️ 실수하기 쉬운 점

- 1부터 e까지 모든 수의 배수를 표시하면 반복 횟수가 두 배 이상 늘어납니다. 약수를 쌍으로 세면 √e까지만 돌면 됩니다.
- 개수가 같을 때 더 작은 수를 골라야 하므로 뒤에서부터 채울 때 >를 쓰면 틀립니다.
- 질문마다 범위를 다시 훑으면 O(e × Q)가 되어 시간 안에 끝나지 않습니다.

## ✅ 배운 것

배수를 표시하는 체로 모든 수의 성질을 한꺼번에 구하고 질문이 많으면 답을 미리 채운 표를 만들어 둡니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] e가 1일 때와 약수 개수가 같은 수가 여럿일 때 확인하기

## 🚀 이어 풀어 볼 문제

- [소수 찾기](https://school.programmers.co.kr/learn/courses/30/lessons/42839) (`42839`) — 수의 성질을 확인하는 기본 문제입니다.
- [파괴되지 않은 건물](https://school.programmers.co.kr/learn/courses/30/lessons/92344) (`92344`) — 질문을 하나씩 처리하지 않고 미리 계산해 두는 다른 방법입니다.
