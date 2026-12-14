# 🧩 미로 탈출

- Programmers ID: 81304
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/81304
- Level: 4
- Source: 2021 카카오 채용연계형 인턴십
- Stage: Level 4 Core 17
- Prerequisites: Level 3 21 합승 택시 요금의 다익스트라, 비트 연산
- Core concepts: 상태를 늘린 다익스트라, 비트마스크

## 🎯 이 문제에서 배우는 것

"어느 방에 있는가"만으로 부족할 때 "함정 상태"를 비트마스크로 덧붙여 다익스트라를 돌리는 방법을 배웁니다.

## 🔎 문제 핵심

방이 1번부터 n번까지 있고 roads의 [P, Q, S]는 P에서 Q로 가는 한 방향 길이며 S만큼 걸립니다. traps의 방에 들어가면 그 방에 연결된 모든 길의 방향이 뒤집힙니다. 다시 들어가면 원래대로 돌아옵니다. start에서 end까지 가장 짧은 시간을 구합니다. 함정은 10개 이하입니다.

## 💭 먼저 생각해 보기

같은 방에 있어도 함정들의 상태가 다르면 갈 수 있는 길이 다릅니다. 함정 하나는 켜짐과 꺼짐 두 가지이니 함정 10개의 상태는 2¹⁰ = 1,024가지입니다. 이 상태를 숫자 하나로 나타내는 방법이 있을까요?

## 🧪 예제 이해하기

n = 3, start = 1, end = 3, 함정은 2번입니다.

```text
길  1 -> 2 (4초)   3 -> 2 (1초)   1 -> 3 (10초)
```

1에서 2로 가면(4초) 2번 함정이 켜져 2에 연결된 길이 뒤집힙니다. 3 -> 2가 2 -> 3이 되어 1초 만에 3에 도착합니다. 4 + 1 = 5초가 1 -> 3의 10초보다 빠르므로 답은 5입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

함정마다 번호를 붙이고 i번 함정이 켜져 있으면 mask의 i번째 비트를 1로 둡니다. 상태 (방, mask)에서 다익스트라를 돌립니다.

길 P -> Q의 방향은 P와 Q 중 정확히 한쪽만 켜져 있을 때 뒤집힙니다. 둘 다 켜져 있으면 두 번 뒤집혀 원래 방향입니다. 그래서 길마다 원래 방향(P에서 Q)과 뒤집힌 방향(Q에서 P)을 모두 저장해 두고 지금 상태에서 맞는 쪽만 씁니다. 함정 방에 들어가면 그 비트를 바꿉니다.

### 🐍 Python 코드

```python
import heapq


def solution(n, start, end, roads, traps):
    trap_bit = [0] * (n + 1)
    for index, trap in enumerate(traps):
        trap_bit[trap] = 1 << index

    graph = [[] for _ in range(n + 1)]
    for p, q, time in roads:
        graph[p].append((q, time, False))
        graph[q].append((p, time, True))

    inf = float("inf")
    distance = [[inf] * (1 << len(traps)) for _ in range(n + 1)]
    distance[start][0] = 0
    heap = [(0, start, 0)]

    while heap:
        total, room, mask = heapq.heappop(heap)
        if room == end:
            return total
        if total > distance[room][mask]:
            continue
        room_active = mask & trap_bit[room] != 0
        for next_room, time, reversed_road in graph[room]:
            next_active = mask & trap_bit[next_room] != 0
            flipped = room_active != next_active
            if flipped != reversed_road:
                continue
            next_mask = mask ^ trap_bit[next_room]
            next_total = total + time
            if next_total < distance[next_room][next_mask]:
                distance[next_room][next_mask] = next_total
                heapq.heappush(heap, (next_total, next_room, next_mask))
```

### 📖 코드 해설

`1 << index`는 index번째 비트만 1인 수입니다. 함정이 아닌 방의 trap_bit은 0이라 `mask & 0`은 늘 0이고 `mask ^ 0`은 mask 그대로입니다. 그래서 함정인지 따로 묻지 않아도 됩니다.

graph[p]의 (q, time, False)는 "원래 방향대로 p에서 q로 간다", graph[q]의 (p, time, True)는 "뒤집혔을 때 q에서 p로 간다"는 뜻입니다. flipped(지금 뒤집혀 있는가)와 reversed_road(이 기록이 뒤집힌 방향인가)가 같을 때만 지나갈 수 있습니다.

```text
mask = 0b101   0번·2번 함정 켜짐
2번 함정 방에 들어감 -> mask ^ 0b100 = 0b001
```

힙에서 end를 처음 꺼낸 순간이 가장 짧은 시간입니다. 다익스트라는 힙에서 꺼낸 상태의 거리가 확정되기 때문입니다.

### ⏱️ 시간 복잡도

방 수를 n, 길 수를 E, 함정 수를 T라 합니다. 상태는 n × 2^T개, 상태마다 연결된 길을 보므로 전체 O(2^T × E × log(n × 2^T))입니다.

### 💾 공간 복잡도

거리 표가 O(n × 2^T)이고 힙도 같은 정도까지 커집니다.

## ⚠️ 실수하기 쉬운 점

- 방만 상태로 두면 함정 상태가 다른 경로를 같은 것으로 보아 답을 놓칩니다.
- 양 끝이 모두 함정이고 둘 다 켜졌으면 길은 원래 방향입니다.
- 함정 방에서 나갈 때가 아니라 들어갈 때 비트를 바꿉니다.

## ✅ 배운 것

지나온 과정이 앞으로의 선택에 영향을 주면, 그 정보를 상태에 붙여 그래프를 넓힌 뒤 같은 최단 경로 알고리즘을 씁니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 함정 두 개 사이의 길이 어느 방향인지 mask별로 표로 그려 보기

## 🚀 이어 풀어 볼 문제

- [합승 택시 요금](https://school.programmers.co.kr/learn/courses/30/lessons/72413) (`72413`) — 상태를 늘리지 않은 다익스트라를 복습합니다.
- [부대복귀](https://school.programmers.co.kr/learn/courses/30/lessons/132266) (`132266`) — 최단 거리를 반대쪽에서 구하는 다른 방법입니다.
