# 🧩 단어 퍼즐

- Programmers ID: 12983
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/12983
- Level: 4
- Source: 2017 팁스타운
- Stage: Level 4 Core 25
- Prerequisites: Level 3 24 거스름돈, 집합, 문자열 슬라이싱
- Core concepts: 문자열 앞부분에 대한 DP, 가장 적은 조각 수

## 🎯 이 문제에서 배우는 것

문자열을 앞에서부터 만들어 가는 DP를 배웁니다. "t의 앞 i글자를 만드는 최소 조각 수"를 차례로 채웁니다.

## 🔎 문제 핵심

단어 조각 strs를 몇 번이든 이어 붙여 문자열 t를 만듭니다. 사용하는 조각 수의 최솟값을 구하고 만들 수 없으면 -1을 돌려줍니다. 조각은 1~5글자이고 t는 최대 2만 글자입니다.

## 💭 먼저 생각해 보기

t의 마지막 조각은 길이가 1~5 중 하나입니다. 마지막 조각이 k글자라면 그 앞의 len(t) - k글자는 더 짧은 같은 문제입니다. 거스름돈 문제에서 금액을 1원씩 늘려 가던 것과 닮지 않았나요?

## 🧪 예제 이해하기

strs = ["a", "ab", "b"], t = "abab"입니다.

```text
앞부분   ""  a   ab  aba  abab
최소      0  1   1    2     2
```

"ab"를 두 번 쓰면 되므로 답은 2입니다. strs = ["ab"], t = "aba"라면 마지막 "a"를 만들 수 없어 -1입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

best[end]는 t[:end]를 만드는 최소 조각 수입니다. best[0] = 0이고 나머지는 처음에 무한대입니다. end마다 조각 길이 length를 보고 t[start:end]가 조각에 있으면 best[start] + 1로 갱신합니다. 조각 모음은 집합으로 만들어 평균 O(1)에 확인합니다.

### 🐍 Python 코드

```python
def solution(strs, t):
    pieces = set(strs)
    lengths = sorted(set(len(piece) for piece in strs))
    impossible = float("inf")
    best = [impossible] * (len(t) + 1)
    best[0] = 0

    for end in range(1, len(t) + 1):
        for length in lengths:
            start = end - length
            if start < 0:
                break
            if best[start] + 1 < best[end] and t[start:end] in pieces:
                best[end] = best[start] + 1

    if best[len(t)] == impossible:
        return -1
    return best[len(t)]
```

### 📖 코드 해설

lengths는 실제 조각에 있는 길이만 오름차순으로 모은 것입니다. start가 0보다 작아지면 그보다 긴 길이도 모두 불가능하므로 break합니다.

조건 `best[start] + 1 < best[end]`를 먼저 확인합니다. 더 좋아지지 않으면 슬라이싱과 집합 검사를 하지 않아 조금 빠릅니다. `and`는 앞 조건이 거짓이면 뒤 조건을 계산하지 않습니다.

무한대에 1을 더해도 무한대라서, 만들 수 없는 앞부분에서는 갱신이 일어나지 않습니다.

### ⏱️ 시간 복잡도

t의 길이를 T라 합니다. 조각 길이는 5가지 이하이고 슬라이싱도 5글자 이하라 O(T)입니다. 조각 집합을 만드는 데 조각 수 S만큼 걸려 전체 O(T + S)입니다.

### 💾 공간 복잡도

best 리스트가 O(T), 조각 집합이 O(S)입니다.

## ⚠️ 실수하기 쉬운 점

- 긴 조각부터 욕심내 붙이는 그리디는 틀립니다. "ab", "aba"로 "abab"를 만들 때 "aba"를 먼저 쓰면 남은 "b"를 만들 수 없습니다.
- 조각마다 t의 모든 위치와 비교하면 조각 수만큼 시간이 더 듭니다.

## ✅ 배운 것

문자열을 앞에서부터 만드는 문제는 "앞부분 길이"를 상태로 한 DP가 되고 동전 문제와 같은 모양으로 채웁니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 만들 수 없는 t로 -1이 나오는지 확인하기

## 🚀 이어 풀어 볼 문제

- [거스름돈](https://school.programmers.co.kr/learn/courses/30/lessons/12907) (`12907`) — 금액을 늘려 가며 채우는 DP를 복습합니다.
- [멀리 뛰기](https://school.programmers.co.kr/learn/courses/30/lessons/12914) (`12914`) — 앞의 몇 칸 결과로 다음 칸을 만드는 DP의 기본형입니다.
