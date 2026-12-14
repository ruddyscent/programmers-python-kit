# 🧩 고고학 최고의 발견

- Programmers ID: 131702
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/131702
- Level: 3
- Source: 연습문제
- Stage: Level 4 Core 20
- Prerequisites: itertools.product, 2차원 리스트 복사, 나머지 연산
- Core concepts: 첫 줄만 완전탐색하고 나머지는 결정하기

## 🎯 이 문제에서 배우는 것

모든 칸의 선택을 다 시도하지 않고 첫 줄만 정하면 나머지가 저절로 결정되는 구조를 찾아 경우의 수를 줄입니다.

## 🔎 문제 핵심

n × n 퍼즐의 각 칸에 시곗바늘이 있고 값은 0(12시), 1(3시), 2(6시), 3(9시)입니다. 한 칸을 돌리면 그 칸과 상하좌우 이웃 칸의 바늘이 모두 시계 방향으로 90도(값 + 1) 돌아갑니다. 모든 바늘을 12시로 만드는 최소 조작 횟수를 구합니다. n은 2 이상 8 이하이고 항상 답이 있습니다.

## 💭 먼저 생각해 보기

한 칸을 네 번 돌리면 제자리이므로 칸마다 0~3번만 돌리면 됩니다. 칸이 64개면 4⁶⁴가지라 다 해 볼 수 없습니다. 첫 줄을 어떻게 돌릴지 정했다고 합시다. 첫 줄의 바늘을 12시로 맞출 수 있는 칸은 이제 둘째 줄밖에 없지 않을까요?

## 🧪 예제 이해하기

clockHands = [[1, 1], [1, 0]]입니다. 첫 줄을 (왼쪽 0번, 오른쪽 1번) 돌리는 경우를 따라가 봅니다.

```text
처음        1 1     첫 줄 오른쪽을 1번   2 2
            1 0     ->                   1 1
둘째 줄 왼쪽  위가 2라 2번 돌림   ->     0 2 / 3 3
둘째 줄 오른쪽 위가 2라 2번 돌림  ->     0 0 / 1 1   마지막 줄이 0이 아님 -> 실패
```

첫 줄의 16가지를 모두 해 보면, 왼쪽 칸만 3번 돌릴 때 세 칸이 한꺼번에 0이 되어 모든 바늘이 12시가 됩니다. 답은 3입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

1. product(range(4), repeat=n)로 첫 줄 n칸을 돌리는 횟수를 모두 만듭니다(4ⁿ가지).
2. 둘째 줄부터는 바로 위 칸을 0으로 만드는 횟수 (4 - 위 칸 값) % 4만큼 돌립니다. 위 칸에 영향을 줄 수 있는 칸은 이제 이 칸뿐이기 때문입니다.
3. 마지막 줄이 모두 0이면 성공이고 돌린 횟수의 최솟값을 기록합니다.

### 🐍 Python 코드

```python
from itertools import product


def solution(clockHands):
    n = len(clockHands)
    best = float("inf")

    def press(board, row, col, times):
        for d_row, d_col in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            r = row + d_row
            c = col + d_col
            if 0 <= r < n and 0 <= c < n:
                board[r][c] = (board[r][c] + times) % 4

    for first_row in product(range(4), repeat=n):
        board = [row[:] for row in clockHands]
        total = 0
        for col, times in enumerate(first_row):
            if times:
                press(board, 0, col, times)
                total += times

        for row in range(1, n):
            for col in range(n):
                times = (4 - board[row - 1][col]) % 4
                if times:
                    press(board, row, col, times)
                    total += times

        if all(value == 0 for value in board[n - 1]):
            best = min(best, total)

    return best
```

### 📖 코드 해설

매개변수 이름 clockHands는 문제의 함수 모양에 맞춘 것이라 snake_case가 아닙니다.

product(range(4), repeat=n)은 0~3 중 하나를 n번 고르는 모든 튜플을 만듭니다. `[row[:] for row in clockHands]`는 줄마다 새 리스트를 만든 복사본이라 입력을 바꾸지 않습니다.

press는 한 칸을 times번 돌린 효과를 한 번에 적용합니다. 칸을 돌리는 순서는 결과에 영향이 없으므로 같은 칸을 여러 번 돌리는 것을 묶어도 됩니다.

all(...)은 모든 값이 조건을 만족할 때 True입니다.

### ⏱️ 시간 복잡도

첫 줄 경우가 4ⁿ가지이고 경우마다 n²칸을 처리하므로 O(4ⁿ × n²)입니다. n = 8이면 약 400만 칸을 처리합니다.

### 💾 공간 복잡도

경우마다 퍼즐 복사본 O(n²)을 만들고 버립니다.

## ⚠️ 실수하기 쉬운 점

- 모든 칸의 경우를 시도하면 4^(n²)가지라 끝나지 않습니다.
- 둘째 줄부터 돌리는 횟수는 자기 칸이 아니라 바로 위 칸의 값으로 정합니다.
- 경우마다 퍼즐을 새로 복사하지 않으면 앞의 시도가 남습니다.

## ✅ 배운 것

한 선택이 정해지면 나머지가 강제되는 구조를 찾으면, 정해야 하는 부분만 완전탐색하면 됩니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 둘째 줄부터 돌리는 횟수가 왜 하나로 정해지는지 말로 설명하기

## 🚀 이어 풀어 볼 문제

- [2차원 동전 뒤집기](https://school.programmers.co.kr/learn/courses/30/lessons/131703) (`131703`) — 조작 한 번이 여러 칸을 함께 바꾸는 판을 다른 규칙으로 다뤄 봅니다.
- [타겟 넘버](https://school.programmers.co.kr/learn/courses/30/lessons/43165) (`43165`) — 모든 선택을 시도하는 완전탐색의 기본형입니다.
