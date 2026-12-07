def solution(coin, cards):
    n = len(cards)
    target = n + 1
    hand = set(cards[:n // 3])
    waiting = set()
    position = n // 3
    round_number = 1

    def take_pair(first, second):
        for card in first:
            partner = target - card
            if partner in second:
                first.remove(card)
                second.remove(partner)
                return True
        return False

    while position < n:
        waiting.add(cards[position])
        waiting.add(cards[position + 1])
        position += 2

        if take_pair(hand, hand):
            pass
        elif coin >= 1 and take_pair(hand, waiting):
            coin -= 1
        elif coin >= 2 and take_pair(waiting, waiting):
            coin -= 2
        else:
            break
        round_number += 1

    return round_number
