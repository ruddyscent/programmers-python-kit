# 🧩 공 이동 시뮬레이션

- Programmers ID: 87391
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/87391
- Level: 3
- Source: 월간 코드 챌린지 시즌3
- Stage: Level 4 Core 29
- Prerequisites: reversed, min과 max로 경계 자르기
- Core concepts: 거꾸로 시뮬레이션, 칸 대신 구간 다루기

## 🎯 이 문제에서 배우는 것

출발점이 너무 많을 때는 도착점에서 거꾸로 되짚으며 "여기로 올 수 있는 출발 칸의 범위"를 구간으로 들고 다닙니다.

## 🔎 문제 핵심

n × m 격자의 모든 칸에서 공을 하나씩 출발시켜 queries를 차례로 적용합니다. 명령 [0, dx]는 열 번호가 작아지는 쪽, [1, dx]는 커지는 쪽, [2, dx]는 행 번호가 작아지는 쪽, [3, dx]는 커지는 쪽으로 dx칸 움직입니다. 격자 밖으로 나가려 하면 가장자리에서 멈춥니다. 마지막에 (x, y)에 있는 출발 칸의 수를 구합니다. n, m은 최대 10⁹입니다.

## 💭 먼저 생각해 보기

칸이 10¹⁸개라 하나씩 움직일 수 없습니다. 행과 열은 따로 움직이니 따로 생각해도 됩니다. 마지막에 (x, y)에 도착하는 공들은 바로 전 단계에 어디에 있었을까요? 그 위치들은 이어진 구간일까요?

## 🧪 예제 이해하기

3 × 3 격자, 도착점 (0, 0), queries = [[0, 1], [2, 2]]입니다.

```text
마지막 명령 [2, 2]를 거꾸로   행 0에 도착한 공은 행 0~2에서 옴   행 범위 0~2
첫 명령 [0, 1]을 거꾸로       열 0에 도착한 공은 열 0~1에서 옴   열 범위 0~1
```

출발 칸은 3 × 2 = 6개입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

도착점을 행 구간 [top, bottom], 열 구간 [left, right]로 시작해 명령을 거꾸로 봅니다. 왼쪽으로 dx(명령 0)를 되짚을 때를 예로 들면 다음과 같습니다.

- left가 0이 아니면 그 구간의 공은 벽에 막히지 않았으므로 원래 dx칸 오른쪽에 있었습니다. left에 dx를 더합니다.
- left가 0이면 벽에 막혀 멈춘 공까지 포함되므로 left는 0 그대로입니다.
- right는 dx를 더하되 m - 1을 넘지 않게 자릅니다.

다른 방향도 같은 방식입니다. 구간이 비면(left > right) 답은 0입니다.

### 🐍 Python 코드

```python
LEFT, RIGHT, UP, DOWN = 0, 1, 2, 3


def solution(n, m, x, y, queries):
    top, bottom = x, x
    left, right = y, y

    for command, dx in reversed(queries):
        if command == LEFT:
            if left > 0:
                left += dx
            right = min(right + dx, m - 1)
        elif command == RIGHT:
            if right < m - 1:
                right -= dx
            left = max(left - dx, 0)
        elif command == UP:
            if top > 0:
                top += dx
            bottom = min(bottom + dx, n - 1)
        else:
            if bottom < n - 1:
                bottom -= dx
            top = max(top - dx, 0)

        if left > right or top > bottom:
            return 0

    return (bottom - top + 1) * (right - left + 1)
```

### 📖 코드 해설

reversed(queries)는 리스트를 뒤에서부터 차례로 꺼내며 복사본을 만들지 않습니다.

left가 0이 아닌데 왼쪽 이동을 되짚어 left + dx가 m - 1보다 커지면, 그 위치에서 출발한 공은 없습니다. 이때 right는 m - 1로 잘려 left > right가 되므로 0을 돌려줍니다.

```text
열 범위 [2, 2], m = 5, 왼쪽 3칸 이동을 되짚음
left = 2 + 3 = 5, right = min(5, 4) = 4  -> 5 > 4 이므로 0
```

### ⏱️ 시간 복잡도

명령 수를 Q라 합니다. 명령마다 상수 시간이라 O(Q)입니다. 격자 크기와는 상관없습니다.

### 💾 공간 복잡도

변수 네 개만 쓰므로 O(1)입니다.

## ⚠️ 실수하기 쉬운 점

- 벽에 붙어 있던 쪽 경계는 되짚을 때 움직이지 않습니다. 벽에서 멈춘 공들이 모두 그 칸으로 모였기 때문입니다.
- 행 명령과 열 명령을 바꿔 적용하기 쉽습니다. 명령 0, 1은 열, 2, 3은 행입니다.
- 결과는 최대 10¹⁸이지만 Python 정수는 그대로 담습니다.

## ✅ 배운 것

결과에서 거꾸로 되짚으면, 많은 출발점을 하나씩 다루는 대신 하나의 구간으로 묶어 다룰 수 있습니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 작은 격자에서 모든 칸을 직접 움직인 결과와 비교하기

## 🚀 이어 풀어 볼 문제

- [파괴되지 않은 건물](https://school.programmers.co.kr/learn/courses/30/lessons/92344) (`92344`) — 칸마다 처리하지 않고 구간 단위로 다룹니다.
- [미로 탈출 명령어](https://school.programmers.co.kr/learn/courses/30/lessons/150365) (`150365`) — 격자 이동 명령을 다루는 다른 문제입니다.
