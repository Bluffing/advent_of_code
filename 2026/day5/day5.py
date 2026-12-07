def process_test(num, btn):
    # [9] [*9] [/2] [1->9] [oct] [bksp]
    if btn == 0: # [9]
        return int(str(num)+'9')
    if btn == 1: # [*9]
        return num*9
    if btn == 2: # [/2]
        return int(num/2)
    if btn == 3: # [1->9]
        return int(str(num).replace('1','9'))
    if btn == 4: # [oct]
        return int(oct(num)[2:])
    if btn == 5: # [bksp]
        if num < 10:
            return 0
        return int(str(num)[:-1])

def process(num, btn):
    # [0->9] [oct] [1->9] [*6] [7] [bksp] [5] [*9] [/2]
    if btn == 0: # [0->9]
        return int(str(num).replace('0','9'))
    if btn == 1: # [oct]
        return int(oct(num)[2:])
    if btn == 2: # [1->9]
        return int(str(num).replace('1','9'))
    if btn == 3: # [*6]
        return num*6
    if btn == 4: # [7]
        return int(str(num)+'7')
    if btn == 5: # [bksp]
        if num < 10:
            return 0
        return int(str(num)[:-1])
    if btn == 6: # [5]
        return int(str(num)+'5')
    if btn == 7: # [*9]
        return num*9
    if btn == 8: # [/2]
        return int(num/2)

def iter(num, left, res):
    if left == 0:
        for i in range(9):
            res[process(num, i)] = 1
    else:
        for i in range(9):
            new_num = process(num, i)
            iter(new_num, left-1, res)
    return res

def main():
    possible = {}
    iter(0, 2, possible)
    print(sum(possible))

def go_test(num):
    res = [
        int(str(num)+'9'), # [9]
        num*9, # [*9]
        int(num/2), # [/2]
        int(str(num).replace('1','9')), # [1->9]
        int(oct(num)[2:]), # [oct]
    ]
    if num > 10:
        res.append(int(str(num)[:-1])) # [bksp]

    return res

def go(num):
    res = [
        int(str(num).replace('0','9')), # [0->1]
        int(oct(num)[2:]),              # [oct]
        int(str(num).replace('1','9')), # [1->9]
        num*6,                          # [*6]
        int(str(num)+'7'),              # [7]
        int(str(num)+'5'),              # [5]
        num*9,                          # [*9]
        int(num/2),                     # [/2]
    ]

    if num > 10:
        res.append(int(str(num)[:-1])) # [bksp]

    return res

def main_2():
    left = [0]
    possible = {}

    while len(left) > 0:
        for n in go(left.pop()):
            if n <= 9999 and n >= 0 and n not in possible:
                possible[n] = 1
                left.append(n)

    print(sum(possible))
            
### read before timing
with open('day5_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('day5_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

main()
main_2()

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")