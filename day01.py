import time
from collections import Counter

def advent1_1():
    file = open('input01.txt')
    ids = list()
    for line in file:
        ids.append(line.strip('\n'))

    c = Counter(ids)
    first = int(c.most_common()[0][0])
    second = int(c.most_common()[1][0])
    third = int(c.most_common()[2][0])
    print(first, second, third)
    print('Res of mult.: ', first*second*third)


def advent1_2():
    file = open('input01.txt')
    ids = list()
    for line in file:
        ids.append(line.strip('\n'))

    c = Counter(ids)
    first = int(c.most_common()[-1][0])
    second = int(c.most_common()[-2][0])
    third = int(c.most_common()[-3][0])
    print(first, second, third)
    print('Res of mult.: ', first*second*third)


if __name__ == '__main__':

    start_time = time.time()
    print('Advent 1')
    advent1_1()
    advent1_2()
    end_time_1 = time.time()
    print("time elapsed: {:.2f}s".format(end_time_1 - start_time))
