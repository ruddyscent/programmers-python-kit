def spell_to_order(spell):
    order = 0
    for char in spell:
        order = order * 26 + (ord(char) - ord("a") + 1)
    return order


def order_to_spell(order):
    chars = []
    while order > 0:
        order -= 1
        chars.append(chr(ord("a") + order % 26))
        order //= 26
    return "".join(reversed(chars))


def solution(n, bans):
    banned_orders = sorted(spell_to_order(spell) for spell in bans)
    for banned in banned_orders:
        if banned <= n:
            n += 1
        else:
            break
    return order_to_spell(n)
