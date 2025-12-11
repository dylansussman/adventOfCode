MAX = 100
pos = 50
counter = 0
with open('input.txt', 'r') as f:
    for line in f:
        original_pos = pos
        direction = line[:1]
        steps = line[1:]
        if direction == 'L':
            pos -= int(steps)
        elif direction == 'R':
            pos += int(steps)

        pos = pos % MAX

        if pos == 0:
            counter += 1
print(counter)