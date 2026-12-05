import csv



with open('input.csv', newline='') as csvfile:
    reader = csv.reader(csvfile)
    dat = list(reader)


ids = {}
for item in dat:
    if item[0] not in ids.keys():
        ids[item[0]] = 1
    else:
        ids[item[0]] += 1


x = sorted(list(ids.items()), key= lambda x: x[1])[0:3]

print(int(x[0][0]) * int(x[1][0]) * int(x[2][0]))