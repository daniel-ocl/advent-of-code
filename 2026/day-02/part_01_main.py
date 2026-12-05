import csv

with open('input.csv') as csvfile:
    reader = csv.reader(csvfile)
    x = list(reader)


path = list(x[0][0])
total_traveled = 0
current_color = 'r'
pattern = list('roygbv')
double_pattern = list('roygbvroygbv')

# roygbv|roygbv|roygbv|roygbv

# two length pattern
# ['r', 'o', 'y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v']

# roygbv pattern
# ['r', 'o', 'y', 'g', 'b', 'v']

# path
# ['v', 'b', 'g', 'y', 'o', 'r']

#print(path.index('r'))

#print(double_pattern.index('r', 1))


for step in path:

    current_index = double_pattern.index(current_color)
    next_index = double_pattern.index(step, current_index+1)

    distance_traveled = next_index-current_index
    total_traveled += distance_traveled
    current_color = double_pattern[next_index]

print(total_traveled)

    







