import csv

student = [
    ['name', 'age', 'phone numbers'],
    ['Begimai', 20, '+996'],
    ['Alina', 18, '+996'],
    ['Aidana', 21, '+996'],
    ['Ailin', 25, '+7'],
    ['aigyl', 15, '+907'],
    ['Begi', 21, '+7'],
    ['Gyliza', 18, '+7'],
    ['Chaxida', 20, '+996']
]
male = [
    ['name', 'age', 'phone numbers'],

]
russ = [
    ['name', 'age', 'phone numbers'],
]

with open('student.csv', 'w', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerows(student)
with open('student.csv', 'r', encoding='utf-8') as f:
    r = csv.reader(f)
    next(r)
    for i in r:
        if i[2] == '+7':
            russ.append([i[0], i[2]])
            male.append(i)
            continue
with open('russia.csv', 'w', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerows(russ)



