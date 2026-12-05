from aocd import get_data, submit
import math

data = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
data = get_data(day=5, year=2026)

ans = 0

buttons = data[1:-1].split("] [") + [None]

obtainable_numbers = set()


def simulate(pressed_buttons):
    n = 0
    for b in pressed_buttons:
        if b is None: continue
        if b == "oct":
            n = int(oct(n)[2:])
        elif b == "bksp":
            x = str(n)[:-1]
            if x == "":
                n = 0
            else:
                n = int(x)
        elif b == "9":
            n = int(str(n) + str(9))
        elif b == "8":
            n = int(str(n) + str(8))
        elif b == "*9":
            n = n * 9
        elif b == "*7":
            n = n * 7
        elif b == "*6":
            n = n * 6
        elif b == "/2":
            n = math.floor(n / 2)
        elif b == "1->9":
            n = int(str(n).replace("1", "9"))
        elif b == "0->5":
            n = int(str(n).replace("0", "5"))
        else:
            raise Exception(f"unseen button: {b}")

    return n


for b1 in buttons:
    for b2 in buttons:
        for b3 in buttons:
            if simulate([b1, b2, b3]) == 19:
                print(b1, b2, b3)
            obtainable_numbers.add(simulate([b1, b2, b3]))

print(sum(obtainable_numbers))
# submit(ans, day=5, year=2026)
