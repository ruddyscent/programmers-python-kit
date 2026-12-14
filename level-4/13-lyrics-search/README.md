# 🧩 가사 검색

- Programmers ID: 60060
- Official link: https://school.programmers.co.kr/learn/courses/30/lessons/60060
- Level: 4
- Source: 2020 KAKAO BLIND RECRUITMENT
- Stage: Level 4 Core 13
- Prerequisites: 정렬, Level 3 이분 탐색, 문자열 뒤집기
- Core concepts: 접두사 범위 세기, bisect, 뒤집은 문자열로 접미사 다루기

## 🎯 이 문제에서 배우는 것

정렬된 단어 목록에서 "이 접두사로 시작하는 단어 수"를 이분 탐색 두 번으로 셉니다. 와일드카드가 앞에 있으면 단어를 뒤집어 같은 방법을 씁니다.

## 🔎 문제 핵심

words는 가사에 나온 단어들이고 queries는 검색 키워드입니다. 키워드의 ?는 아무 글자 하나와 맞습니다. ?는 키워드의 앞쪽이나 뒤쪽에만 몰려 있습니다. 키워드마다 맞는 단어 수를 순서대로 돌려줍니다. 단어와 키워드는 각각 최대 10만 개입니다.

## 💭 먼저 생각해 보기

"mo??"와 맞는 단어는 길이가 4이고 "mo"로 시작합니다. 길이 4인 단어를 사전순으로 정렬하면 "mo"로 시작하는 단어들은 한곳에 붙어 있습니다. 그 구간의 시작과 끝은 어떻게 찾을까요?

## 🧪 예제 이해하기

words = ["moon", "mood", "noon", "soon"]입니다.

```text
mo??   "moaa" 이상 "mozz" 이하      mood, moon        2개
??on   뒤집어 "no??" -> 뒤집은 단어 중 "noaa"~"nozz"
       뒤집은 단어: doom, noom, noon, noos -> noom, noon, noos  3개
????   길이 4 단어 전체                                4개
s?     길이 2 단어 없음                                0개
```

답은 [2, 3, 4, 0]입니다.

## 🛠️ 풀이 1. 이해하기 쉬운 방법

### 💡 아이디어

단어를 길이별로 나눠 정렬한 리스트(forward)와, 뒤집어서 정렬한 리스트(backward)를 만듭니다.

?가 뒤에 있는 키워드는 ?를 모두 "a"로 바꾼 문자열과 "z"로 바꾼 문자열 사이에 있는 단어 수를 셉니다. ?가 앞에 있으면 키워드를 뒤집어 backward에서 같은 방법으로 셉니다. "?????"처럼 모두 ?인 키워드도 이 방법으로 그 길이의 모든 단어가 세어집니다.

### 🐍 Python 코드

```python
from bisect import bisect_left, bisect_right


def count_in_range(sorted_words, pattern):
    low = pattern.replace("?", "a")
    high = pattern.replace("?", "z")
    return bisect_right(sorted_words, high) - bisect_left(sorted_words, low)


def solution(words, queries):
    forward = {}
    backward = {}
    for word in words:
        forward.setdefault(len(word), []).append(word)
        backward.setdefault(len(word), []).append(word[::-1])
    for length in forward:
        forward[length].sort()
        backward[length].sort()

    answer = []
    for query in queries:
        length = len(query)
        if length not in forward:
            answer.append(0)
        elif query[0] != "?":
            answer.append(count_in_range(forward[length], query))
        else:
            answer.append(count_in_range(backward[length], query[::-1]))
    return answer
```

### 📖 코드 해설

setdefault(key, [])는 키가 없으면 빈 리스트를 넣고 있으면 기존 리스트를 돌려줍니다. 그래서 `forward.setdefault(len(word), []).append(word)` 한 줄로 길이별 목록에 단어를 더합니다. word[::-1]은 문자열을 뒤집은 새 문자열입니다.

bisect_left(리스트, low)는 low 이상인 첫 위치, bisect_right(리스트, high)는 high보다 큰 첫 위치입니다. 두 위치의 차이가 low 이상 high 이하인 단어 수입니다. 길이가 같은 단어끼리만 비교하므로 "mo"로 시작하는 길이 4 단어는 모두 "moaa"와 "mozz" 사이에 들어갑니다.

```text
정렬된 길이 4 단어   mood  moon  noon  soon
bisect_left("moaa")  0
bisect_right("mozz")             2
개수                 2 - 0 = 2
```

이 문제는 트라이(글자 나무)에 길이별 개수를 저장하는 풀이로도 유명합니다. 다만 단어 길이의 합이 100만이라 Python에서는 노드마다 딕셔너리를 만드는 트라이가 메모리를 많이 씁니다. 정렬과 이분 탐색은 같은 일을 리스트 두 개로 합니다.

### ⏱️ 시간 복잡도

단어 수를 W, 키워드 수를 Q, 단어 길이의 최댓값을 L이라 합니다. 정렬이 O(W log W × L), 키워드마다 문자열 만들기와 이분 탐색이 O(L log W)라 전체 O((W + Q) × L log W)입니다. 문자열 비교가 길이에 비례해 L을 곱했습니다.

### 💾 공간 복잡도

정방향과 뒤집은 단어 목록이 단어 길이의 합만큼, 곧 O(W × L) 이하입니다. 반환 리스트는 O(Q)입니다.

## ⚠️ 실수하기 쉬운 점

- 길이를 나누지 않으면 "mo??"를 셀 때 "moon"과 "moonlight"가 함께 범위에 들어갑니다.
- ?가 앞에 있는 키워드를 정방향 목록에서 찾으면 범위가 맞지 않습니다.
- 키워드마다 모든 단어와 글자를 비교하면 최악에 100억 번 넘게 비교합니다.

## ✅ 배운 것

정렬된 목록에서 접두사가 같은 원소는 한 구간에 모이므로, 그 개수는 이분 탐색 두 번으로 셉니다.

## 🔁 다시 풀어보기

- [ ] 프로그래머스에서 직접 작성한 코드로 채점 통과하기
- [ ] 1주일 뒤 힌트 없이 다시 풀기
- [ ] 풀이 방법과 알고리즘을 선택한 이유 설명하기
- [ ] 모두 ?인 키워드와 해당 길이의 단어가 없는 키워드를 확인하기

## 🚀 이어 풀어 볼 문제

- [\[3차\] 자동완성](https://school.programmers.co.kr/learn/courses/30/lessons/17685) (`17685`) — 여러 단어의 접두사를 함께 다루는 문제를 다른 조건으로 만나 봅니다.
- [전화번호 목록](https://school.programmers.co.kr/learn/courses/30/lessons/42577) (`42577`) — 정렬하면 접두사가 이웃한다는 성질을 복습합니다.
