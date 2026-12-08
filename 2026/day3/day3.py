def main(text_input):
    counter = 0

    width = len(text_input[0])
    height = len(text_input)

    for x1 in range(width):
        for y1 in range(height):
            if (text_input[x1][y1]) == '#':
                max_length = min(width-x1, height-y1)
                for side in range(1, max_length):
                    if (text_input[x1+side][y1] == '#') and (text_input[x1][y1+side] == '#') and (text_input[x1+side][y1+side] == '#'):
                        counter+=1
    print(counter)

def main_2(text_input):
    counter = 0
    width = len(text_input[0])
    height = len(text_input)

    def in_box(x, y):
        return x >= 0 and y >= 0 and x < width and y < height


    for x1 in range(width):
        for y1 in range(height):
            if (text_input[x1][y1]) == '#':
                max_x = min(width-x1, height-y1+1)
                max_y = min(height-y1, x1+1)
                for add_x in range(1, max_x):
                    for add_y in range(0, max_y):
                        x2 = x1 + add_x
                        y2 = y1 + add_y

                        if not in_box(x2, y2) or text_input[x2][y2] != '#':
                            continue

                        x3 = x2 - add_y
                        y3 = y2 + add_x
                        if not in_box(x3, y3) or text_input[x3][y3] != '#':
                            continue

                        x4 = x3 - add_x
                        y4 = y3 - add_y
                        if not in_box(x4, y4) or text_input[x4][y4] != '#':
                            continue

                        # print(f'x: {x1}, y: {y1}')
                        # print(f'add_x: {add_x}, add_y: {add_y}')
                        # print(f'({x1}, {y1}) ({x2}, {y2}) ({x3}, {y3}) ({x4}, {y4})')
                        # print()
                        counter+=1
    print(counter)
            
### read before timing
with open('day3_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('day3_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

# main(test)
#main_2(test)

main(real)
main_2(real)

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")