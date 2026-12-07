# 🧩 기둥과 보 설치

- Programmers ID: 60061
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/60061
- Level: 3
- Source: 2020 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 28
- Prerequisites: 집합과 튜플, 조건식 정리, 정렬
- Core concepts: 규칙을 함수로 옮기기, 바꿔 보고 안 되면 되돌리기

## 🎯 이 문제에서 배우는 것

복잡한 설치 규칙을 확인 함수 하나로 옮기고 "일단 바꾼 뒤 규칙을 어기면 되돌리는" 방식으로 구현량을 줄입니다.

## 🔎 문제 핵심

n × n 벽면에 기둥과 보를 설치하거나 삭제합니다. build_frame의 [x, y, a, b]에서 a는 0이면 기둥, 1이면 보이고 b는 0이면 삭제, 1이면 설치입니다. 기둥은 위로, 보는 오른쪽으로 한 칸 길이입니다.

- 기둥: 바닥 위에 있거나, 보의 한쪽 끝 위에 있거나, 다른 기둥 위에 있어야 합니다.
- 보: 한쪽 끝이 기둥 위에 있거나, 양쪽 끝이 다른 보와 연결되어야 합니다.

규칙을 어기게 되는 작업은 무시합니다. 마지막 구조물을 [x, y, a] 리스트로 x, y, a 순으로 정렬해 돌려줍니다.

## 💭 먼저 생각해 보기

설치할 때는 새 구조물 하나만 확인하면 됩니다. 삭제할 때는 그 구조물에 기대던 다른 구조물이 무너질 수 있습니다. 어떤 구조물이 영향을 받는지 하나하나 따지는 대신 모두 다시 확인하면 어떨까요? 작업은 1,000번 이하입니다.

## 🧪 예제 이해하기

n = 5에서 다음 작업을 합니다.

```text
[1,0,0,1]  (1,0) 기둥 설치     바닥 위라 성공
[1,1,1,1]  (1,1) 보 설치       왼쪽 끝이 기둥 위라 성공
[2,1,0,1]  (2,1) 기둥 설치     보의 오른쪽 끝 위라 성공
[1,0,0,0]  (1,0) 기둥 삭제     (1,1) 보가 받침을 잃음 -> 무시
```

결과는 [[1, 0, 0], [1, 1, 1], [2, 1, 0]]입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

구조물을 (x, y, 종류) 튜플로 집합에 저장합니다. is_valid는 한 구조물이 규칙을 지키는지 집합만 보고 확인합니다.

- 설치: 집합에 넣고 그 구조물이 규칙을 어기면 뺍니다.
- 삭제: 집합에서 빼고 남은 구조물 중 하나라도 규칙을 어기면 다시 넣습니다.

### 🐍 Python 코드

```python
PILLAR = 0
BEAM = 1


def solution(n, build_frame):
    structures = set()

    def is_valid(x, y, kind):
        if kind == PILLAR:
            return (
                y == 0
                or (x, y - 1, PILLAR) in structures
                or (x - 1, y, BEAM) in structures
                or (x, y, BEAM) in structures
            )
        return (
            (x, y - 1, PILLAR) in structures
            or (x + 1, y - 1, PILLAR) in structures
            or ((x - 1, y, BEAM) in structures and (x + 1, y, BEAM) in structures)
        )

    def all_valid():
        for x, y, kind in structures:
            if not is_valid(x, y, kind):
                return False
        return True

    for x, y, kind, action in build_frame:
        item = (x, y, kind)
        if action == 1:
            structures.add(item)
            if not is_valid(x, y, kind):
                structures.remove(item)
        else:
            structures.remove(item)
            if not all_valid():
                structures.add(item)

    return sorted([list(item) for item in structures])
```

### 📖 코드 해설

기둥 조건의 (x - 1, y, BEAM)은 왼쪽에서 오는 보의 오른쪽 끝, (x, y, BEAM)은 그 자리에서 시작하는 보의 왼쪽 끝입니다. 보 조건의 (x, y - 1, PILLAR)와 (x + 1, y - 1, PILLAR)는 보의 왼쪽 끝과 오른쪽 끝 아래에 있는 기둥입니다.

PILLAR와 BEAM처럼 이름을 붙인 상수를 쓰면 0과 1이 무엇을 뜻하는지 코드에서 바로 보입니다.

리스트 [x, y, a]는 정렬할 때 x, y, a 순서로 비교되므로 sorted 한 번으로 문제의 정렬 기준을 맞춥니다. n은 입력이 항상 벽 안에 있다고 했으므로 코드에서 쓰지 않습니다.

### ⏱️ 시간 복잡도

작업 수를 M이라 합니다. 구조물은 M개 이하이고 삭제할 때 모두 확인하므로 작업당 O(M), 전체 O(M²)입니다. M = 1,000이면 약 100만 번입니다.

### 💾 공간 복잡도

구조물 집합이 O(M)입니다.

## ⚠️ 실수하기 쉬운 점

- 삭제 후 바로 옆 구조물만 확인하면 놓치는 경우가 생기기 쉽습니다. 입력이 작으니 전체 확인이 안전합니다.
- 보의 "양쪽 끝이 다른 보와 연결"은 왼쪽과 오른쪽 보가 둘 다 있어야 합니다.
- 같은 x, y에서는 기둥이 보보다 앞에 오도록 정렬합니다.

## ✅ 배운 것

규칙이 복잡하면 바꾸기 전에 예측하지 말고 바꾼 뒤 확인 함수로 검사하고 필요하면 되돌립니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 양쪽 보에 걸린 보를 설치하고 한쪽 보를 지우는 예를 따라가기

## 🚀 이어 풀어 볼 문제

- [표 편집](https://school.programmers.co.kr/learn/courses/30/lessons/81303) (`81303`) — 삭제와 되돌리기를 구현하는 문제입니다.
- [블록 게임](https://school.programmers.co.kr/learn/courses/30/lessons/42894) (`42894`) — 규칙을 꼼꼼히 옮겨야 하는 다른 구현 문제입니다.
