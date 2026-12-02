def main(text_input):
    path = text_input[0]
    s = 'roygbv' * len(path)

    dist = 1

    for c in path:
        while c != s[dist]:
            dist+=1
        dist+=1

    dist-=1
    print(dist)

def main_2(text_input):
    print(len(text_input[0])*6-5) # count individual char if ur a bum

### read before timing
with open('day2_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('day2_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

# main(test)
# main_2(test)

main(real)
main_2(real)

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")