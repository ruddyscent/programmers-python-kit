# 🧩 표 병합

- Programmers ID: 150366
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/150366
- Level: 3
- Source: 2023 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 12
- Prerequisites: 11 호텔 방 배정, 2차원 좌표를 번호로 바꾸기
- Core concepts: 유니온 파인드로 그룹 관리, 값은 대표 칸에만 저장

## 🎯 이 문제에서 배우는 것

여러 칸이 하나처럼 움직이는 상황을 유니온 파인드로 표현하고 그룹의 값은 대표 칸 한 곳에만 둡니다.

## 🔎 문제 핵심

50 × 50 표에 명령을 차례로 실행합니다.

- `UPDATE r c value`: (r, c) 칸의 값을 바꿉니다.
- `UPDATE value1 value2`: 값이 value1인 모든 칸을 value2로 바꿉니다.
- `MERGE r1 c1 r2 c2`: 두 칸을 합칩니다. 값이 하나만 있으면 그 값을, 둘 다 있으면 (r1, c1)의 값을 갖습니다.
- `UNMERGE r c`: 그 칸이 속한 병합을 모두 풉니다. 값은 (r, c)에만 남고 나머지는 빈칸이 됩니다.
- `PRINT r c`: 그 칸의 값을, 비어 있으면 "EMPTY"를 결과에 넣습니다.

PRINT 결과를 순서대로 리스트로 돌려줍니다.

## 💭 먼저 생각해 보기

병합된 칸 하나의 값을 바꾸면 같은 그룹의 모든 칸이 바뀝니다. 칸마다 값을 따로 들고 있으면 그룹 전체를 매번 고쳐야 합니다. 그룹마다 대표 칸을 하나 정하고 값을 거기에만 두면 어떨까요?

## 🧪 예제 이해하기

```text
UPDATE 1 1 cat      (1,1) = cat
MERGE 1 1 1 2       (1,1)과 (1,2)가 한 그룹, 값 cat
UPDATE 1 2 dog      그룹의 값 = dog
PRINT 1 1           dog
UNMERGE 1 1         (1,1)만 dog를 갖고 (1,2)는 빈칸
PRINT 1 1           dog
PRINT 1 2           EMPTY
```

결과는 ["dog", "dog", "EMPTY"]입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

(r, c)를 0부터 2499까지의 번호로 바꿉니다. parent는 유니온 파인드의 부모, values는 대표 칸의 값입니다. 대표가 아닌 칸의 values는 쓰지 않습니다.

- 칸의 값을 읽거나 쓸 때는 find로 대표를 찾아 그 값을 씁니다.
- 값으로 찾는 UPDATE는 대표 칸들의 값만 보면 됩니다.
- UNMERGE는 대표가 같은 칸을 모두 찾아 처음 상태로 되돌린 뒤 지정한 칸에만 값을 둡니다.

### 🐍 Python 코드

```python
SIZE = 50


def solution(commands):
    cell_count = SIZE * SIZE
    parent = list(range(cell_count))
    values = [None] * cell_count

    def cell_id(row, col):
        return (int(row) - 1) * SIZE + (int(col) - 1)

    def find(cell):
        root = cell
        while parent[root] != root:
            root = parent[root]
        while parent[cell] != root:
            next_cell = parent[cell]
            parent[cell] = root
            cell = next_cell
        return root

    answer = []
    for command in commands:
        parts = command.split()
        name = parts[0]

        if name == "UPDATE" and len(parts) == 4:
            values[find(cell_id(parts[1], parts[2]))] = parts[3]
        elif name == "UPDATE":
            old_value, new_value = parts[1], parts[2]
            for cell in range(cell_count):
                if values[cell] == old_value:
                    values[cell] = new_value
        elif name == "MERGE":
            first = find(cell_id(parts[1], parts[2]))
            second = find(cell_id(parts[3], parts[4]))
            if first == second:
                continue
            merged_value = values[first] if values[first] is not None else values[second]
            parent[second] = first
            values[second] = None
            values[first] = merged_value
        elif name == "UNMERGE":
            target = cell_id(parts[1], parts[2])
            root = find(target)
            kept_value = values[root]
            members = [cell for cell in range(cell_count) if find(cell) == root]
            for cell in members:
                parent[cell] = cell
                values[cell] = None
            values[target] = kept_value
        else:
            value = values[find(cell_id(parts[1], parts[2]))]
            answer.append(value if value is not None else "EMPTY")

    return answer
```

### 📖 코드 해설

None은 "값이 없음"을 뜻합니다. 대표가 아닌 칸의 values는 MERGE와 UNMERGE에서 늘 None으로 정리하므로, 값으로 찾는 UPDATE가 전체 칸을 훑어도 대표 칸만 바뀝니다.

find는 두 번 돕니다. 첫 반복으로 대표를 찾고 두 번째 반복으로 지나온 칸들이 대표를 바로 가리키게 합니다. 11번과 같은 경로 압축입니다.

UNMERGE에서는 members를 먼저 모두 모은 뒤 부모를 되돌립니다. 되돌리면서 find를 부르면 이미 끊긴 칸 때문에 그룹을 잘못 판단합니다.

`A if 조건 else B`는 조건이 참이면 A, 거짓이면 B가 되는 조건 표현식입니다.

### ⏱️ 시간 복잡도

명령 수를 Q, 칸 수를 C = 2,500이라 합니다. 값으로 찾는 UPDATE와 UNMERGE가 O(C)이고 나머지는 거의 상수 시간이라 전체 O(Q × C)입니다. 최대 약 250만 번입니다.

### 💾 공간 복잡도

parent와 values가 O(C), 반환 리스트가 PRINT 수만큼입니다.

## ⚠️ 실수하기 쉬운 점

- MERGE에서 두 칸이 이미 같은 그룹이면 아무것도 하지 않습니다.
- UPDATE는 공백으로 나눈 조각 수로 두 형태를 구분합니다.
- UNMERGE 뒤에 값을 남길 칸은 대표 칸이 아니라 명령에 적힌 칸입니다.

## ✅ 배운 것

그룹의 정보를 대표 한 곳에만 두면 그룹 전체를 바꾸는 명령도 한 번의 대입으로 끝납니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 이미 병합된 두 칸을 다시 MERGE할 때를 확인하기

## 🚀 이어 풀어 볼 문제

- [섬 연결하기](https://school.programmers.co.kr/learn/courses/30/lessons/42861) (`42861`) — 유니온 파인드로 그룹을 합치는 기본 문제입니다.
- [네트워크](https://school.programmers.co.kr/learn/courses/30/lessons/43162) (`43162`) — 연결된 무리를 세는 다른 방법과 비교합니다.
