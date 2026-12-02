import time
from collections import Counter

def advent2_1():
    file = open('input02.txt')
    program = file.read().strip('\n')
    distance = 0
    waypoints = 'roygbvroygbv'
    distances = dict()
    for start_color in 'roygbv':
        for end_color in 'roygbv':
            start = waypoints.find(start_color)
            dist = waypoints[start + 1:].find(end_color) + 1
            distances[(start_color, end_color)] = dist

    #print(distances)

    start_color = waypoints[0]
    for inst in program:
        distance += distances[(start_color, inst)]
        start_color = inst

    print('Distance: ', distance)


def advent2_2():
    file = open('input02.txt')
    program = file.read().strip('\n')
    #program = 'groovyyoyo'
    instructions = {'r':0, 'o':0, 'y':0, 'g':0, 'b':0, 'v':0}
    for inst in program:
        instructions[inst] += 1
    distance = 0
    waypoints = 'roygbvroygbv'
    distances = dict()
    for start_color in 'roygbv':
        distances[start_color] = ['q','q','q','q','q','q']
        for end_color in 'roygbv':
            start = waypoints.find(start_color)
            dist = waypoints[start + 1:].find(end_color)
            distances[start_color][dist] = end_color

    print(distances)

    color = waypoints[0]
    for _ in range(len(program)):
        for choice in range(5, -1, -1):
            prefered = distances[color][choice]
            if instructions[prefered] > 0:
                distance += (choice + 1)
                instructions[prefered] -= 1
                print(prefered)
                color = prefered
                break
                
    
    print('Distance: ', distance)


if __name__ == '__main__':

    start_time = time.time()
    print('Advent 2')
    #advent2_1()
    advent2_2()
    end_time_1 = time.time()
    print("time elapsed: {:.2f}s".format(end_time_1 - start_time))
