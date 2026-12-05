import csv

with open('input.csv', newline="") as csvfile:
    reader = csv.reader(csvfile)
    forest = []
    for row in reader:
        forest.append(list(row[0]))


# The basic logic I see
"""
Loop through each row -- There will only be squares if there are multiple trees on that row.
We want to save every pair of trees in each row
"""
squares = 0


def get_pairs(row_index: int, row_list: list):
    pairs = []
    for i, left in enumerate(row_list):
        for j, right in enumerate(row_list):
            if i < j:
                if left == "#" and right == "#":
                    pairs.append((row_index, (i, j), j-i))

    return pairs


#4, (0, 2), 2
def check_bounds(row_index, dist) -> bool:
    

    if row_index + dist >= len(all_pairs):
        return False
    else:
        return True



row = ['#', '.', '#', '#', '#']

all_pairs = []
for i, row in enumerate(forest):
    all_pairs.append(get_pairs(i, row))



# so we can look at each pair
# if there is a pair, we look at the distance (downward) to see if there is another pair with the same coords
# if so, trees += 1

for row in all_pairs:
    for pair in row:

        row_index, cords, dist = pair

        if check_bounds(row_index, dist):
            if (row_index + dist, cords, dist) in all_pairs[row_index + dist]:
                squares += 1

print(squares)
