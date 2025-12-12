with open('input.txt', 'r') as file:
    ranges = file.readline().split(",")
    doubles = []
    for r in ranges:
        min = int(r.split("-")[0])
        max = int(r.split("-")[1])
        current = min
        while current <= max:
            current_str = str(current)
            current_len = int(len(current_str))
            if current_len % 2 == 0:
                has_double = True
                for i in range(current_len // 2):
                    if current_str[i] != current_str[i + current_len // 2]:
                        has_double = False
                        break
                if has_double:
                    doubles.append(current)
            current += 1
print(sum(doubles))