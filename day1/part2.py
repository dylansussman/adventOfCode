MAX = 100
pos = 50
counter = 0
with open('input.txt', 'r') as f:
    for line in f:
        direction = line[:1]
        steps = line[1:]

        full, partial = divmod(int(steps), MAX)
        counter += full

        if direction == 'L':
            next_pos = pos - partial
        elif direction == 'R':
            next_pos = pos + partial

        if pos != 0:
            if direction == 'L' and next_pos <= 0:
                counter += 1
            elif direction == 'R' and next_pos >= MAX:
                counter += 1

        pos = next_pos % MAX
print(counter)