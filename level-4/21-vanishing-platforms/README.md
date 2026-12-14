# 🧩 사라지는 발판

- Programmers ID: 92345
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/92345
- Level: 3
- Source: 2022 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 21
- Prerequisites: 재귀, 튜플 반환, 백트래킹
- Core concepts: 두 사람 게임 탐색(미니맥스), 이기는 쪽은 빨리·지는 쪽은 늦게

## 🎯 이 문제에서 배우는 것

두 사람이 번갈아 최선을 다하는 게임을 재귀로 끝까지 탐색하는 방법을 배웁니다. 결과를 "이기는가"와 "몇 번 움직이는가" 두 값으로 돌려줍니다.

## 🔎 문제 핵심

보드의 1은 발판, 0은 빈 곳입니다. A가 먼저, 이후 번갈아 상하좌우의 발판으로 한 칸 움직입니다. 움직이면 원래 있던 발판이 사라집니다. 자기 차례에 갈 곳이 없거나, 두 사람이 같은 발판에 있다가 상대가 떠나 발판이 사라지면 집니다. 이길 수 있는 사람은 최대한 빨리, 질 수밖에 없는 사람은 최대한 늦게 끝내려 합니다. 게임이 끝날 때까지 두 사람이 움직인 횟수의 합을 구합니다.

## 💭 먼저 생각해 보기

보드는 5 × 5 이하라 모든 수를 끝까지 따라가 볼 수 있습니다. 내 차례에 "이 칸으로 가면 상대가 진다"는 수가 하나라도 있으면 나는 이깁니다. 그런 수가 없으면 어떤 수를 골라야 할까요?

## 🧪 예제 이해하기

board = [[1, 1, 1, 1]], A는 0번 칸, B는 3번 칸입니다.

```text
A B 위치   [A . . B]
A 이동     [x A . B]   A가 1번 칸으로
B 이동     [x A B x]   B가 2번 칸으로
A 이동     [x x A x]   A가 B 칸으로 (발판 1번 사라짐)
B 차례     B의 발판(2번)은 남아 있지만 이웃이 모두 없음 -> B 패배
```

A가 세 번째 움직임으로 이기므로 답은 3입니다. 두 사람 모두 매 차례 갈 곳이 하나뿐이라 이 흐름밖에 없습니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

play(움직일 사람, 상대)는 (움직일 사람이 이기는가, 남은 움직임 수)를 돌려줍니다.

- 움직일 사람의 발판이 이미 없으면 (False, 0)입니다.
- 갈 수 있는 칸마다 발판을 지우고 상대 차례를 재귀로 부릅니다. 상대가 지면 그 수는 이기는 수입니다.
- 이기는 수가 있으면 그중 가장 짧은 것을, 없으면 지는 수 중 가장 긴 것을 고릅니다. 갈 곳이 없으면 (False, 0)입니다.

### 🐍 Python 코드

```python
def solution(board, aloc, bloc):
    rows = len(board)
    cols = len(board[0])

    def play(mover, other):
        row, col = mover
        if board[row][col] == 0:
            return False, 0

        winning_moves = []
        losing_moves = []
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            next_row = row + d_row
            next_col = col + d_col
            if not (0 <= next_row < rows and 0 <= next_col < cols):
                continue
            if board[next_row][next_col] == 0:
                continue
            board[row][col] = 0
            other_wins, moves = play(other, (next_row, next_col))
            board[row][col] = 1
            if other_wins:
                losing_moves.append(moves + 1)
            else:
                winning_moves.append(moves + 1)

        if winning_moves:
            return True, min(winning_moves)
        if losing_moves:
            return False, max(losing_moves)
        return False, 0

    return play(tuple(aloc), tuple(bloc))[1]
```

### 📖 코드 해설

재귀를 부르기 전에 board[row][col] = 0으로 발판을 지우고 돌아온 뒤 1로 되돌립니다. 다른 수를 시도할 때 보드가 원래대로 있어야 하기 때문입니다. 그래서 함수가 끝나면 입력 board도 처음과 같습니다.

play(other, (next_row, next_col))에서 두 사람의 자리가 바뀝니다. 다음 차례에는 상대가 움직일 사람이고 방금 움직인 사람은 새 위치의 "상대"가 됩니다.

같은 발판에 함께 있다가 상대가 떠나면, 다음 차례에 내 발판 값이 0이 되어 있으므로 첫 줄에서 (False, 0)이 됩니다.

### ⏱️ 시간 복잡도

칸 수를 C라 합니다. 한 차례에 갈 수 있는 곳이 최대 4개이고 게임은 최대 C번 움직이면 끝나므로 O(4^C)로 어림할 수 있습니다. 실제로는 지나간 발판이 사라져 갈 곳이 빠르게 줄어들고 5 × 5에서도 금방 끝납니다.

### 💾 공간 복잡도

재귀 깊이가 O(C)입니다. 보드는 복사하지 않고 고쳤다가 되돌립니다.

## ⚠️ 실수하기 쉬운 점

- 지는 쪽이 가장 짧은 수를 고르면 답이 달라집니다. 지는 쪽은 가장 긴 수를 고릅니다.
- 재귀에서 돌아온 뒤 발판을 되돌리지 않으면 다른 수를 시도할 때 보드가 틀립니다.
- 처음부터 갈 곳이 없으면 움직임 수는 0입니다.

## ✅ 배운 것

두 사람 게임은 "상대를 지게 만드는 수가 있는가"를 재귀로 따지면 되고 승패와 함께 움직임 수처럼 필요한 값을 묶어 돌려줍니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 두 사람이 같은 칸에서 시작하는 경우를 손으로 따라가기

## 🚀 이어 풀어 볼 문제

- [여행경로](https://school.programmers.co.kr/learn/courses/30/lessons/43164) (`43164`) — 고쳤다가 되돌리는 백트래킹을 복습합니다.
- [게임 맵 최단거리](https://school.programmers.co.kr/learn/courses/30/lessons/1844) (`1844`) — 같은 격자에서 한 사람만 움직이는 최단 거리 문제와 비교합니다.
