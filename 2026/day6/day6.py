def print_sqr(sqr):
    for row in sqr:
        print(row)

def main(text_input):
    # load dict
    connections = {}
    for line in text_input:
        s = line.split('-')
        l = s[0]
        r = s[1].split(',')
        if l not in connections:
            connections[l] = {}
        for k in r:
            connections[l][k] = 1
        for r_l in r:
            if r_l not in connections:
                connections[r_l] = {}
            connections[r_l][l] = 1

    width = int(len(connections)**0.5)
    row = [0]*width
    passed = {row[0]:1}

    # find corner
    for k, v in connections.items():
        if len(v) == 2: 
            row[0] = k
            for c in v:
                connections[c].pop(k)
            break

    # first row
    for i in range(width-1):
        for conn in connections[row[i]]:
            if len(connections[conn]) <= 2:
                for c in connections[conn]:
                    connections[c].pop(conn)
                row[i+1] = conn
                passed[conn] = 1
                break
        connections[row[i]].pop(row[i+1])

    # rest
    for y in range(int(width/2) - 1):
        for i in range(width):
            for c in connections[row[i]]:
                if c not in passed:
                    row[i] = c
                    passed[c] = 1

    print([c for c in connections[row[int(width/2)]] if c not in passed][0])

def main_2(text_input):
    # load dict
    connections = {}
    for line in text_input:
        s = line.split('-')
        l = s[0]
        r = s[1].split(',')
        if l not in connections:
            connections[l] = {}
        for k in r:
            connections[l][k] = 1
        for r_l in r:
            if r_l not in connections:
                connections[r_l] = {}
            connections[r_l][l] = 1

    width = int(len(connections)**0.5)
    row = [0]*width
    passed = {row[0]:1}

    sqr = []
    for y in range(width):
        sqr.append(['----']*width)

    # find corner
    for k, v in connections.items():
        if len(v) == 2: 
            row[0] = k
            sqr[0][0] = f'{str(k):>4}'
            for c in v:
                connections[c].pop(k)
            break

    # first row
    for i in range(width-1):
        for conn in connections[row[i]]:
            if len(connections[conn]) <= 2:
                for c in connections[conn]:
                    connections[c].pop(conn)
                row[i+1] = conn
                sqr[0][i+1] = f'{str(conn):>4}'
                passed[conn] = 1
                break
        connections[row[i]].pop(row[i+1])

    coords = {}

    # rest
    for y in range(width):
        for i in range(width):
            for c in connections[row[i]]:
                if c not in passed:
                    row[i] = c
                    sqr[y+1][i] = f'{str(c):>4}'
                    if int(c) in [1, 2, 3, 2026]:
                        coords[int(c)] = [i,y+1]
                    passed[c] = 1
    # print_sqr(sqr)
    # print(width)
    print(coords)

    # hand calc because im cool and all that
    x = 47 - 2
    y = 30 + 6
    print(x, y)
    # print([c for c in connections[row[int(width/2)]] if c not in passed][0])
            
### read before timing
with open('day6_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('day6_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

# main(test)
# main_2(test)

# main(real)
main_2(real)

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")