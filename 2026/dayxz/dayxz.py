def main(text_input):
    counter = 0
    for line in text_input:
        print(line)
    print(counter)

def main_2(text_input):
    counter = 0
    for line in text_input:
        print(line)
    print(counter)
            
### read before timing
with open('dayxz_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('dayxz_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

main(test)
# main_2(test)

# main(real)
# main_2(real)

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")