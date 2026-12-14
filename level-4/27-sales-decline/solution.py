def solution(sales, links):
    n = len(sales)
    children = [[] for _ in range(n + 1)]
    for leader, member in links:
        children[leader].append(member)

    order = [1]
    for employee in order:
        order.extend(children[employee])

    absent = [0] * (n + 1)
    present = [0] * (n + 1)
    for employee in reversed(order):
        present[employee] = sales[employee - 1]
        if not children[employee]:
            continue

        base = 0
        extra = float("inf")
        for child in children[employee]:
            base += min(absent[child], present[child])
            extra = min(extra, max(0, present[child] - absent[child]))
        present[employee] += base
        absent[employee] = base + extra

    return min(absent[1], present[1])
