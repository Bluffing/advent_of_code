def check_sol(l, sol):
    if len(sol) == 0:
        return False

    s = (sol*len(l))[0:len(l)]
    if l == s:
        return True
    for i, c in enumerate(s):
        if l[i] == '?':
            continue
        elif c == l[i]:
            continue
        else:
            return False
    return True
    

def go_in(line, sol, ind):
    if check_sol(line, sol):
        return len(sol)
    if line[ind] == '?':
        return min(
            go_in(line, sol+'r', ind+1),
            go_in(line, sol+'o', ind+1),
            go_in(line, sol+'y', ind+1),
            go_in(line, sol+'g', ind+1),
            go_in(line, sol+'b', ind+1),
            go_in(line, sol+'v', ind+1),
        )
    else:
        return go_in(line, sol+line[ind], ind+1)


def brute(text_input):
    counter = 0
    for line in text_input:
        # res = waawaa(line, '', 0)
        counter += go_in(line, '', 0)
        # print(line, res)
    print(counter)

# 8057
def main(text_input):
    counter = 0
    for line in text_input:
        length = len(line)
        for i in range(1, length):
            compare = []
            for j in range(int(length/i)):
                compare.append(line[j*i:(j+1)*i])
            mod = length%i
            if mod != 0:
                compare.append(line[-(mod):] + '?'*(i-mod))
            good = True
            for x in range(i):
                c = ''
                for y in range(len(compare)):
                    current = compare[y][x]
                    if current == '?':
                        continue
                    elif c == '':
                        c = current
                        continue
                    elif c != current:
                        good = False
                        break
                if not good:
                    break
            if good:
                counter += i
                break
        if not good:
            counter += len(line)
    print(counter)

# 1921
def main_2(text_input):
    barcode = ''
    for line in text_input:
        barcode += line
    main([barcode])
            
### read before timing
with open('day4_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('day4_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

# main(test)
# main_2(test)

# brute(real)
main(real)
# main_2(real)

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")