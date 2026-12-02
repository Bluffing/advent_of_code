def main(text_input):
    bloo = {}
    for line in text_input:
        line = line
        if line not in bloo:
            bloo[line] = 1
        else:
            bloo[line] += 1
        # print(line)
    # print(bloo)

    max = [(0,0),(0,0),(0,0)]
    # print(max[0][1])
    for k,v in bloo.items():
        if v > max[0][1]:
            max[2] = max[1]
            max[1] = max[0]
            max[0] = (k,v)
        elif v > max[1][1]:
            max[2] = max[1]
            max[1] = (k,v)
        elif v > max[2][1]:
            max[2] = (k,v)

    total = int(max[0][0]) * int(max[1][0]) * int(max[2][0])
    # print(max[0][0])
    # print(max[1][0])
    # print(max[2][0])
    print('total : ' + str(total))

def main_2(text_input):
    bloo = {}
    for line in text_input:
        line = line
        if line not in bloo:
            bloo[line] = 1
        else:
            bloo[line] += 1
        # print(line)
    # print(bloo)

    max = [(0,9999999999),(0,9999999999),(0,9999999999)]
    # print(max[0][1])
    for k,v in bloo.items():
        if v < max[0][1]:
            max[2] = max[1]
            max[1] = max[0]
            max[0] = (k,v)
        elif v < max[1][1]:
            max[2] = max[1]
            max[1] = (k,v)
        elif v < max[2][1]:
            max[2] = (k,v)

    total = int(max[0][0]) * int(max[1][0]) * int(max[2][0])
    # print(max[0][0])
    # print(max[1][0])
    # print(max[2][0])
    print('total : ' + str(total))
            
### read before timing
with open('day1_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('day1_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

main(real)
main_2(real)

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")