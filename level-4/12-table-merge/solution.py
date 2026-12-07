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
