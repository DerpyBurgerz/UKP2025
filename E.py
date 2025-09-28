def extend_range(bits, start, end):
    best_score = end - start
    current_score = best_score
    best_end = end
    current_end = end
    # extend to right
    while current_score + length - current_end > best_score:
        if current_end >= length:
            break
        if bits[current_end] == '0':
            current_score += 1
        else:
            current_score -= 1
        if current_score > best_score:
            best_end = current_end
            best_score = current_score

        current_end += 1

    best_start = start
    current_start = best_start - 1
    # extend to left
    while current_score + current_start > best_score:
        if current_start < 0:
            break
        if bits[current_start] == '0':
            current_score += 1
        else:
            current_score -= 1
        if current_score > best_score:
            best_start = current_start
            best_score = current_score

        current_start -= 1
    return best_start, best_end, best_score




length = int(input())

print(f"1 {length}")
attempt_nr = 0
while True:
    if attempt_nr == 124:
        raise Exception("oh no we didn't do it :(")
    bits = input().split()
    bits.append('1')
    rate = int(input())
    if rate >= 70:
        exit()
    best_starts = []
    best_ends = []
    best_len = 0

    current_start = 0

    # Largest 0 streak
    for i, b in enumerate(bits):
        if b == '1':
            if i - current_start > best_len:
                best_starts = [current_start]
                best_ends = [i]
                best_len = i - current_start
            elif i - current_start == best_len:
                best_starts.append(current_start)
                best_ends.append(i)
            current_start = i + 1



    best_start = None
    best_end = None
    best_score = 0
    for s, e in zip(best_starts, best_ends):
        start, end, score = extend_range(bits, s, e)
        if score > best_score:
            best_score = score
            best_start = start
            best_end = end

    print(f"{best_start + 1} {best_end}")