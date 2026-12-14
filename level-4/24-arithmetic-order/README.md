# 🧩 사칙연산

- Programmers ID: 1843
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/1843
- Level: 4
- Source: 코딩테스트 고득점 Kit 동적계획법(Dynamic Programming)
- Stage: Level 4 Core 24
- Prerequisites: 23 최적의 행렬 곱셈
- Core concepts: 구간 DP, 최댓값과 최솟값을 함께 기록하기

## 🎯 이 문제에서 배우는 것

뺄셈이 있으면 최댓값만 기억해서는 부족합니다. 구간마다 최댓값과 최솟값을 함께 저장하는 구간 DP를 배웁니다.

## 🔎 문제 핵심

arr에 숫자와 연산자 "+", "-"가 번갈아 문자열로 들어 있습니다. 괄호를 쳐서 계산 순서를 바꿀 수 있을 때, 나올 수 있는 결과의 최댓값을 구합니다. 숫자는 최대 101개입니다.

## 💭 먼저 생각해 보기

A - B를 가장 크게 만들려면 A는 크게, B는 작게 해야 합니다. 그러려면 오른쪽 묶음의 "가장 작은 값"도 알아야 합니다. 그럼 가장 작은 값은 어떻게 만들까요?

## 🧪 예제 이해하기

arr = ["7", "-", "2", "-", "3"]입니다.

```text
(7 - 2) - 3 = 2
7 - (2 - 3) = 8
```

두 번째 방법이 더 크므로 답은 8입니다. 오른쪽 묶음 2 - 3이 가장 작은 값 -1이 되어 7에서 빼질 때 결과가 커졌습니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

숫자 numbers와 연산자 operators를 나눕니다. biggest[left][right]와 smallest[left][right]에 left번부터 right번 숫자까지의 최댓값과 최솟값을 저장합니다. 마지막으로 계산할 연산자 위치 split마다 다음과 같이 계산합니다.

- `+`: 최대 = 왼쪽 최대 + 오른쪽 최대, 최소 = 왼쪽 최소 + 오른쪽 최소
- `-`: 최대 = 왼쪽 최대 - 오른쪽 최소, 최소 = 왼쪽 최소 - 오른쪽 최대

23번처럼 짧은 구간부터 채웁니다.

### 🐍 Python 코드

```python
def solution(arr):
    numbers = [int(arr[index]) for index in range(0, len(arr), 2)]
    operators = [arr[index] for index in range(1, len(arr), 2)]
    n = len(numbers)

    biggest = [[0] * n for _ in range(n)]
    smallest = [[0] * n for _ in range(n)]
    for index in range(n):
        biggest[index][index] = numbers[index]
        smallest[index][index] = numbers[index]

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            high = float("-inf")
            low = float("inf")
            for split in range(left, right):
                if operators[split] == "+":
                    high = max(high, biggest[left][split] + biggest[split + 1][right])
                    low = min(low, smallest[left][split] + smallest[split + 1][right])
                else:
                    high = max(high, biggest[left][split] - smallest[split + 1][right])
                    low = min(low, smallest[left][split] - biggest[split + 1][right])
            biggest[left][right] = high
            smallest[left][right] = low

    return biggest[0][n - 1]
```

### 📖 코드 해설

arr의 짝수 번째는 숫자, 홀수 번째는 연산자입니다. range(0, len(arr), 2)는 0, 2, 4, ...를 만듭니다. operators[split]은 split번 숫자와 split + 1번 숫자 사이의 연산자입니다.

float("-inf")와 float("inf")는 어떤 수보다 작은 값과 큰 값이라 첫 비교에서 바로 바뀝니다.

```text
numbers    7   2   3
operators    -   -
구간 [1,2]  2 - 3 -> 최대 -1, 최소 -1
구간 [0,2]  split 0: 7 - 최소[1,2] = 7 - (-1) = 8
            split 1: 최대[0,1] - 3 = 5 - 3 = 2   -> 최대 8
```

### ⏱️ 시간 복잡도

숫자 수를 N이라 합니다. 구간이 O(N²)개, 구간마다 나누는 위치가 O(N)개라 O(N³)입니다.

### 💾 공간 복잡도

두 표가 O(N²)입니다.

## ⚠️ 실수하기 쉬운 점

- 최댓값만 저장하면 뺄셈 오른쪽에 가장 작은 값을 넣는 경우를 놓칩니다.
- 숫자가 문자열이므로 int로 바꿔야 합니다.
- 뺄셈의 최솟값은 왼쪽 최소에서 오른쪽 최대를 뺍니다.

## ✅ 배운 것

연산이 값을 뒤집을 수 있으면(뺄셈처럼) 양 끝값인 최댓값과 최솟값을 함께 들고 다닙니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 덧셈만 있는 식에서 최댓값과 최솟값이 같은지 확인하기

## 🚀 이어 풀어 볼 문제

- [최적의 행렬 곱셈](https://school.programmers.co.kr/learn/courses/30/lessons/12942) (`12942`) — 구간 DP의 기본 모양을 복습합니다.
- [N으로 표현](https://school.programmers.co.kr/learn/courses/30/lessons/42895) (`42895`) — 작은 묶음의 결과를 조합해 큰 결과를 만듭니다.
