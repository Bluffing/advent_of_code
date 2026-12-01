def main():
    bloo = {}
    # with open('day1_input_test.txt') as file:
    with open('day1_input.txt') as file:
        for line in file:
            line = line.strip()
            if line not in bloo:
                bloo[line] = 1
            else:
                bloo[line] += 1
            # print(line)
    print(bloo)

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
    print(max[0][0])
    print(max[1][0])
    print(max[2][0])
    print('total : ' + str(total))

def main_2():
    bloo = {}
    # with open('day1_input_test.txt') as file:
    with open('day1_input.txt') as file:
        for line in file:
            line = int(line.strip())
            if line not in bloo:
                bloo[line] = 1
            else:
                bloo[line] += 1
            # print(line)
    print(bloo)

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

    total = max[0][0] * max[1][0] * max[2][0]
    print(max[0][0])
    print(max[1][0])
    print(max[2][0])
    print('total : ' + str(total))
            
from datetime import datetime
startTime = datetime.now()

# main()
main_2()

print(f"{(datetime.now() - startTime).microseconds / 1000} ms")