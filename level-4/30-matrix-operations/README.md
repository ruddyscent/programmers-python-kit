# 🧩 행렬과 연산

- Programmers ID: 118670
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/118670
- Level: 4
- Source: 2022 KAKAO TECH INTERNSHIP
- Stage: Level 4 Core 30
- Prerequisites: deque의 appendleft, pop, popleft
- Core concepts: 움직이는 부분만 deque로 나누기, 회전을 끝 원소 이동으로 바꾸기

## 🎯 이 문제에서 배우는 것

행렬 전체를 매번 옮기지 않고 실제로 바뀌는 부분을 deque 몇 개로 나눠 연산마다 상수 번만 움직입니다.

## 🔎 문제 핵심

행렬 rc에 연산 operations를 차례로 적용한 결과를 돌려줍니다.

- ShiftRow: 모든 행이 한 칸씩 아래로 내려가고 마지막 행이 맨 위로 갑니다.
- Rotate: 가장 바깥쪽 테두리의 원소들이 시계 방향으로 한 칸씩 돌아갑니다.

행 × 열은 최대 10만, 연산도 최대 10만 개입니다.

## 💭 먼저 생각해 보기

Rotate 한 번에 테두리 원소를 모두 옮기면, 테두리가 10만 칸 가까이일 때 연산 10만 번이 100억 번이 됩니다. 테두리가 돌 때 실제로 "다른 줄로 넘어가는" 원소는 네 모서리 근처의 몇 개뿐이지 않을까요?

## 🧪 예제 이해하기

rc = [[1, 2, 3], [4, 5, 6]]입니다.

```text
Rotate      1 2 3      4 1 2
            4 5 6  ->  5 6 3

ShiftRow    1 2 3      4 5 6
            4 5 6  ->  1 2 3
```

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

행렬을 세 부분으로 나눕니다.

```text
left   middle   right
 1     [2]       3
 4     [5]       6
```

- left: 첫 열을 담은 deque
- right: 마지막 열을 담은 deque
- middle: 각 행의 가운데 부분을 deque로 담고 그 행들을 다시 deque로 묶은 것

ShiftRow는 세 deque에서 마지막 원소를 맨 앞으로 옮기면 됩니다. Rotate는 네 모서리에서 원소 하나씩만 옮깁니다.

1. left의 맨 위가 첫 행 middle의 맨 앞으로
2. 첫 행 middle의 맨 뒤가 right의 맨 위로
3. right의 맨 아래가 마지막 행 middle의 맨 뒤로
4. 마지막 행 middle의 맨 앞이 left의 맨 아래로

### 🐍 Python 코드

```python
from collections import deque


def solution(rc, operations):
    left = deque(row[0] for row in rc)
    right = deque(row[-1] for row in rc)
    middle = deque(deque(row[1:-1]) for row in rc)

    for operation in operations:
        if operation == "ShiftRow":
            left.appendleft(left.pop())
            right.appendleft(right.pop())
            middle.appendleft(middle.pop())
        else:
            middle[0].appendleft(left.popleft())
            right.appendleft(middle[0].pop())
            middle[-1].append(right.pop())
            left.append(middle[-1].popleft())

    answer = []
    for first, inner, last in zip(left, middle, right):
        answer.append([first] + list(inner) + [last])
    return answer
```

### 📖 코드 해설

deque는 양쪽 끝에서 넣고 빼는 일이 O(1)입니다. pop()과 append()는 오른쪽 끝, popleft()와 appendleft()는 왼쪽 끝을 다룹니다.

Rotate의 네 줄은 순서가 중요합니다. 1번에서 첫 행 middle에 원소를 넣은 다음 2번에서 맨 뒤를 꺼내므로, 열이 2개라 middle이 비어 있어도 방금 넣은 원소가 그대로 right로 넘어갑니다.

ShiftRow의 middle.appendleft(middle.pop())은 행 deque 자체를 옮기므로 행 안의 원소는 건드리지 않습니다.

마지막 합치기에서는 zip()으로 세 deque를 앞에서부터 한 행씩 함께 읽습니다. deque는 양쪽 끝은 빠르지만 middle[index]처럼 가운데를 번호로 읽으면 끝에서부터 찾아가야 해서 느립니다. 그래서 번호 대신 순서대로 읽습니다.

```text
Rotate 후   left [4, 5]   middle [[1], [6]]   right [2, 3]
결과        [4, 1, 2]
            [5, 6, 3]
```

### ⏱️ 시간 복잡도

행 수를 R, 열 수를 C, 연산 수를 K라 합니다. 처음 나누기와 마지막 합치기가 O(R × C), 연산마다 O(1)이라 전체 O(R × C + K)입니다.

### 💾 공간 복잡도

세 deque와 결과 행렬이 O(R × C)입니다.

## ⚠️ 실수하기 쉬운 점

- 리스트로 테두리를 매번 옮기면 효율성 테스트를 통과하지 못합니다.
- middle[i]의 맨 앞과 맨 뒤 원소는 모서리가 아니라 모서리 바로 옆 원소입니다.
- 열이 2개인 행렬에서 middle이 빈 deque여도 Rotate가 맞게 동작하는지 확인합니다.

## ✅ 배운 것

큰 자료가 통째로 도는 것처럼 보여도 실제로 자리가 바뀌는 곳은 경계 몇 군데입니다. 그 경계를 deque의 끝으로 만들면 연산이 상수 시간이 됩니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 2 × 2 행렬에서 Rotate를 네 번 하면 처음으로 돌아오는지 확인하기

## 🚀 이어 풀어 볼 문제

- [표 편집](https://school.programmers.co.kr/learn/courses/30/lessons/81303) (`81303`) — 원소를 옮기지 않고 연결만 바꿔 빠르게 처리합니다.
- [프로세스](https://school.programmers.co.kr/learn/courses/30/lessons/42587) (`42587`) — deque로 앞뒤를 오가는 기본 문제입니다.
