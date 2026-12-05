import csv

with open('input.csv') as csvfile:
    reader = csv.reader(csvfile)
    x = list(reader)


path = list(x[0][0])
total_traveled = 0
current_color = 'r'
pattern = list('roygbv')
double_pattern = list('roygbvroygbv')

colors_remaining = {}
for step in path:
    if step not in colors_remaining.keys():
        colors_remaining[step] = 1
    else:
        colors_remaining[step] += 1

# roygbv|roygbv|roygbv|roygbv

# two length pattern
# ['r', 'o', 'y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v']

# roygbv pattern
# ['r', 'o', 'y', 'g', 'b', 'v']

# path
# ['v', 'b', 'g', 'y', 'o', 'r']

# num_directions
# {'v': 3, 'r': 1, 'b': 1, 'g': 1}

# total_traveled
# current_color = 'r'

# maximum_distance_list = second_index : first_index+1 REVERSE


def get_maximum_distance_list(current_color: str) -> list:

    f_index = double_pattern.index(current_color)+1
    l_index = double_pattern.index(current_color, double_pattern.index(current_color)+1)
    maximum_distance_list = double_pattern[f_index:l_index]
    maximum_distance_list.reverse()
    maximum_distance_list.insert(0, current_color)

    return maximum_distance_list


def get_distance_between_two_colors(current_color: str, next_color: str):

    current_index = double_pattern.index(current_color)
    next_index = double_pattern.index(next_color, current_index+1)

    distance_traveled = next_index-current_index
    return distance_traveled

def use_a_color(used_color: str):

    if colors_remaining[used_color] == 1:
        colors_remaining.pop(used_color)
    else:
        colors_remaining[used_color] -= 1


print(colors_remaining)
# iterate once per direction
for i in range(len(path)):

    # ['r', 'v', 'b', 'g', 'y', 'o']
    # prioritizes low index
    ideal_colors = get_maximum_distance_list(current_color)

    distance_this_step = 0
    picked_color = None

    for ideal_color in ideal_colors:
        # color can be used
        if ideal_color in colors_remaining.keys():
            distance_this_step = get_distance_between_two_colors(current_color, ideal_color)
            use_a_color(ideal_color)
            picked_color = ideal_color
            break

    print(f'{current_color} | {ideal_colors} | {picked_color} | {distance_this_step} | {colors_remaining}')

    total_traveled += distance_this_step
    current_color = picked_color

print(total_traveled)





