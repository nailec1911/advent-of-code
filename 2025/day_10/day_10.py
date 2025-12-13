from itertools import combinations
from z3 import Int, Optimize, Sum


f = [
"[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}",
"[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}",
"[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}",
]
f = [e[:-1] for e in list(open("input.txt"))]


def get_light(light):
    l = len(light) - 2
    binstr = light[-2:0:-1].translate(str.maketrans({'.': '0', '#': '1'}))
    return int(binstr, 2), l

def get_btn(btn):
    res = 0
    btn = [int(e) for e in btn[1:-1].split(',')]
    for e in btn:
        res |= 1 << (e)
    return res

def get_btn_vals(btn):
    return [int(e) for e in btn[1:-1].split(',')]

def results_btns(btns):
    nb = 0
    for x in btns:
        nb ^= x
    return nb

def solve_machine_part2(btns2, jolts):
    opt = Optimize()

    presses = [Int(f"x{i}") for i in range(len(btns2))]
    for x in presses:
        opt.add(x >= 0)

    for i, target in enumerate(jolts):
        btns_results = [
            presses[j]
            for j, btn in enumerate(btns2)
            if i in btn
        ]
        opt.add(Sum(btns_results) == target)

    opt.minimize(Sum(presses))
    opt.check()
    model = opt.model()
    return sum(model[x].as_long() for x in presses)


grid = []
for i, line in enumerate(f):
    x = line.split(' ')
    lights, buttons, jolts = x[0], x[1:-1], x[-1]
    lights, len_lig = get_light(lights)
    btns2 = sorted([get_btn_vals(btn) for btn in buttons], key=lambda a: len(a), reverse=True)
    buttons = [get_btn(btn) for btn in buttons]
    jolts = get_btn_vals(jolts)
    grid.append([lights, buttons, btns2, jolts, len_lig])


part1 = 0
part2 = 0
i = 0
for light, buttons, btns2, jolts, len_lig in grid:
    # print(i)
    i += 1
    found = False
    length = 0
    while not found:
        length += 1
        possibilities = list(combinations(buttons, length))
        for pos in possibilities:
            res = results_btns(pos)
            if res == light:
                found = True
                part1 += length
                break
    part2 += solve_machine_part2(btns2, jolts)


print(part1)
print(part2)
