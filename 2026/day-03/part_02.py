import csv

with open('input.csv', newline="") as csvfile:
    reader = csv.reader(csvfile)
    forest = []
    trees = []
    for i, row in enumerate(reader):
        for j, square in enumerate(row[0]):
            if square == "#":
                trees.append((i, j))

squares = 0

# square
#[(0, 0), (0, 4), (4, 0), (4, 4)]

# rotated
#[(0, 2), (2, 0), (2, 4), (4, 2)]
#[(0, 4), (2, 0), (4, 6), (6, 2)]

# look at a square
# find all squares with new_i >= i, new_j >= j
# once we have those 2 points, run it through a checker
# if all 4 points exist, squares += 1

"""

(0, 2) 
(2, 4) (i_dist, j_dist = 2)
(4, 2) (i + j_dist, j - i_dist) (i_dist = 2, j_dist = |2|)
(2, 0) (i - i_dist, j - j_dist)

(0, 0)
(0, 4) (i_dist = 0, j_dist = 4)
(4, 4) (i + j_dist, j - i_dist) (i_dist = 4, j_dist = 0)
(0 , 4) (i - i_dist, j - j_dist)

"""

def _in_bounds(t1: tuple, t2: tuple) -> bool:
    pass

def check_square(t1:tuple, t2:tuple) -> int:

    # currently
    # (0, 1), (1, 4), (3, 0), (5, 2)

    # expected
    # (0, 1), (1, 4), (4, 3), (3, 0)

    i, j = t1
    new_i, new_j = t2
    i_dist = abs(new_i-i)
    j_dist = abs(new_j-j)

    t3 = (new_i+j_dist, new_j-i_dist)
    i, j = t2
    new_i, new_j = t3
    i_dist = abs(new_i-i)
    j_dist = abs(new_j-j)

    
    t4 = (new_i-j_dist, new_j-i_dist)

    # (1, 4) --> (4, 3) --> (3, 0)

    
    if t1 in trees and t2 in trees and t3 in trees and t4 in trees:
        #print(f'{t1}, {t2}, {t3}, {t4}')
        return 1
    else:
        return 0

#print(trees)
# trees
# [(0, 1), (1, 4), (3, 0), (4, 3)]
for tree in trees:
    larger_trees = [x for x in trees if (x[0] > tree[0] and x[1] >= tree[1])]
    # tree = (0, 4)
    # trees = [(0, 4), (2, 0), (4, 6), (6, 2)]
    # larger_trees = [(0, 4), (4, 6)]

    for next_tree in larger_trees:
        squares += check_square(tree, next_tree)



print(f'Total Squares: {squares}')
    