# 🧩 최적의 행렬 곱셈

- Programmers ID: 12942
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/12942
- Level: 3
- Source: 연습문제
- Stage: Level 4 Core 23
- Prerequisites: 2차원 리스트, Level 3 DP, 행렬 곱셈의 크기 규칙
- Core concepts: 구간 DP, 마지막으로 나누는 위치 고르기

## 🎯 이 문제에서 배우는 것

"짧은 구간의 답으로 긴 구간의 답을 만든다"는 구간 DP를 처음 배웁니다.

## 🔎 문제 핵심

matrix_sizes에 곱할 행렬들의 크기 [행, 열]이 순서대로 있습니다. a × b 행렬과 b × c 행렬을 곱하면 곱셈을 a × b × c번 합니다. 행렬의 순서는 그대로 두고 괄호만 바꿔 곱하는 순서를 정할 때, 곱셈 횟수의 최솟값을 구합니다. 행렬은 최대 200개입니다.

## 💭 먼저 생각해 보기

A, B, C를 곱하는 방법은 (AB)C와 A(BC) 두 가지입니다. 행렬이 많아지면 괄호 치는 방법이 폭발적으로 늘어납니다. 어떤 방법이든 "마지막 곱셈"은 왼쪽 묶음과 오른쪽 묶음을 곱하는 것입니다. 그 경계를 정하면 양쪽은 더 짧은 같은 문제가 되지 않을까요?

## 🧪 예제 이해하기

크기가 2 × 4, 4 × 3, 3 × 5인 세 행렬입니다.

```text
(AB)C   2×4×3 = 24,  그 결과 2×3과 C를 곱함 2×3×5 = 30   합 54
A(BC)   4×3×5 = 60,  A와 4×5를 곱함 2×4×5 = 40          합 100
```

답은 54입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

cost[left][right]는 left번부터 right번 행렬까지 곱하는 최소 횟수입니다. 행렬 하나는 0입니다. 마지막으로 나누는 위치 split마다

cost[left][split] + cost[split + 1][right] + (left의 행 수) × (split의 열 수) × (right의 열 수)

를 계산해 가장 작은 값을 고릅니다. 짧은 구간부터 채워야 긴 구간을 계산할 때 필요한 값이 준비되어 있습니다.

### 🐍 Python 코드

```python
def solution(matrix_sizes):
    n = len(matrix_sizes)
    rows = [size[0] for size in matrix_sizes]
    cols = [size[1] for size in matrix_sizes]
    cost = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            best = float("inf")
            for split in range(left, right):
                candidate = (
                    cost[left][split]
                    + cost[split + 1][right]
                    + rows[left] * cols[split] * cols[right]
                )
                best = min(best, candidate)
            cost[left][right] = best

    return cost[0][n - 1]
```

### 📖 코드 해설

왼쪽 묶음을 곱하면 rows[left] × cols[split] 행렬이, 오른쪽 묶음을 곱하면 rows[split + 1] × cols[right] 행렬이 됩니다. 곱할 수 있는 입력이므로 cols[split]과 rows[split + 1]은 같습니다. 그래서 마지막 곱셈은 rows[left] × cols[split] × cols[right]번입니다.

괄호 안의 긴 식은 여러 줄로 나눠 썼습니다. Python은 괄호 안에서 줄을 바꿔도 한 식으로 읽습니다.

```text
length = 2   cost[0][1], cost[1][2]
length = 3   cost[0][2] = min(split 0, split 1)
```

### ⏱️ 시간 복잡도

행렬 수를 N이라 합니다. 구간이 O(N²)개이고 구간마다 나누는 위치를 O(N)개 보므로 O(N³)입니다. N = 200이면 약 130만 번입니다.

### 💾 공간 복잡도

cost 표가 O(N²)입니다.

## ⚠️ 실수하기 쉬운 점

- 왼쪽 위부터 행 순서대로 채우면 긴 구간을 계산할 때 짧은 구간 값이 아직 없을 수 있습니다. 길이 순으로 채웁니다.
- 매번 가장 작은 곱셈부터 하는 그리디는 최솟값을 보장하지 않습니다.

## ✅ 배운 것

구간 DP는 "마지막으로 어디서 나누는가"를 모두 시도하고 짧은 구간부터 채웁니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 행렬 네 개로 cost 표를 손으로 채워 보기

## 🚀 이어 풀어 볼 문제

- [사칙연산](https://school.programmers.co.kr/learn/courses/30/lessons/1843) (`1843`) — 같은 구간 DP에 최댓값과 최솟값을 함께 기록합니다.
- [정수 삼각형](https://school.programmers.co.kr/learn/courses/30/lessons/43105) (`43105`) — 작은 문제의 답을 재사용하는 DP를 복습합니다.
