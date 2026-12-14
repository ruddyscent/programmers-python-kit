def solution(k, room_number):
    next_room = {}
    answer = []

    for wanted in room_number:
        path = []
        room = wanted
        while room in next_room:
            path.append(room)
            room = next_room[room]

        answer.append(room)
        next_room[room] = room + 1
        for visited in path:
            next_room[visited] = room + 1

    return answer
