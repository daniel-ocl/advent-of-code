import csv


with open(file='input.csv', newline="") as csvfile:
    reader = csv.reader(csvfile)
    turns = list(reader)

dial = 50
zeros = 0

# we want to find the number of times any click causes the dial to point to 0
# during AND at end of a rotation 

# dial is between [0, 99] --> [0, 99]-->[0, 99]
# 100 = 0
# -1 == 99
def click_right(dial):
    rotations = 0
    dial += 1
    if dial == 100:
        dial = 0
        rotations +=1

    return [dial, rotations]


def click_left(dial):
    rotations = 0
    dial -= 1
    if dial == 0:
        rotations += 1
    if dial == -1:
        dial = 99

    return [dial, rotations]


for turn in turns:
    dir = turn[0][0]
    amt = int(turn[0][1::])
    x = dial
    old_zeros = zeros

    


    if dir == 'R':

        for _ in range(amt):
            dial, rotations = click_right(dial)
            zeros += rotations

    if dir == 'L':

        for _ in range(amt):
            dial, rotations = click_left(dial)
            zeros += rotations


    print(f'{x} | {turn} | {dial} | {zeros - old_zeros}')


print(zeros)









    