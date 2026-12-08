def build(text_input):
    pos = {}
    links = {}
    between = {}

    for line in text_input:
        spl = line.split(' ')
        key = spl[0]

        if len(spl) == 4:
            p = spl[3].split(',')
            pos[key] = [int(p[0]), int(p[1])]
            continue
        if len(spl) == 5:
            p = spl[2].split(',')
            links[key] = [spl[4], int(p[0]), int(p[1])]
            continue
        if len(spl) == 6:
            between[key] = [spl[3], spl[5]]
            continue

    return pos, links, between

def main(text_input):
    pos, links, between = build(text_input)

    def find(to_find):
        if to_find in pos:
            # print('found', to_find, 'at', pos[to_find])
            return pos[to_find]
        if to_find in links:
            l = links[to_find]
            s = find(l[0])
            # print('found', to_find, 'at', [s[0] + l[1], s[1] + l[2]])
            return [s[0] + l[1], s[1] + l[2]]
        if to_find in between:
            b = between[to_find]
            p1 = find(b[0])
            p2 = find(b[1])
            # print('finding', to_find, 'between', b[0], p1, 'and', b[1], p2, ':', [p1[0] + int((p2[0]-p1[0])/2), p1[1] + int((p2[1]-p1[1])/2)])
            return [p1[0] + int((p2[0]-p1[0])/2), p1[1] + int((p2[1]-p1[1])/2)]

    # print(pos, links, between)
    print("part 1", find('SHOVEL'))

def main_2(text_input):
    pos, links, between = build(text_input)

    def find(to_find):
        if to_find in pos:
            print('found', to_find, 'at', pos[to_find])
            return pos[to_find]
        if to_find in links:
            l = links[to_find]
            print('try', to_find, 'linked to', l[0], "offset by", l[1], l[2])
            s = find(l[0])
            print(s)
            print('found', to_find, 'at', [s[0] + l[1], s[1] + l[2]])
            return [s[0] + l[1], s[1] + l[2]]
        if to_find in between:
            b = between[to_find]
            print('try', to_find, 'between', b[0], 'and', b[1])
            p1 = find(b[0])
            p2 = find(b[1])
            print('found', to_find, 'between', b[0], p1, 'and', b[1], p2, ':', [p1[0] + int((p2[0]-p1[0])/2), p1[1] + int((p2[1]-p1[1])/2)])
            return [p1[0] + int((p2[0]-p1[0])/2), p1[1] + int((p2[1]-p1[1])/2)]
        print("NOT FOUND WTF")

    # print(pos, links, between)
    print("2", find('X'))
            
### read before timing
with open('day7_input_test.txt') as file:
    test = [l.strip() for l in file.readlines()]
with open('day7_input.txt') as file:
    real = [l.strip() for l in file.readlines()]

from time import perf_counter
startTime = perf_counter()

# main(test)
# main_2(test)

main(real)
# main_2(real)

print(f"{(perf_counter() - startTime) * 1000:.3f} ms")