from pathlib import Path
from collections import Counter


class RobotPath:
    '''

    # r - r = 6
    # r - o = 1
    # r - v = 5

    # a chars distance from itself is the length of the waypoint segment: 6
    # any char has a defined distance from r:


    # this implies that a distance from any character going forward to 'r' is 6 - the distance from r to the char

    # How can we solve this generically, what is the distance from any char to any other char:
    # if c2 == c1: 6
    # if c2 > c2: red_distance(c2) - red_distance(c1)
    # if c2 < c1, we need to travel to 6 - red_distance(c1) + red_distance(c2)

    '''


    red_distance = {'r': 0, 'o' : 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    starting = "r"

    def __init__(self, program):
        self.program = program

    def get_program_distance(self):

        previous_instruction = self.starting
        distance = 0
        for instruction in self.program:
            distance += self.get_distance_between_points(previous_instruction, instruction)
            previous_instruction = instruction

        return distance

    def get_maximum_program_distance(self):
        counter = Counter(self.program)

        previous_instruction = self.starting
        distance = len(self.red_distance)

        while counter:
            if previous_instruction in counter:
                distance += (counter[previous_instruction] - 1) * len(self.red_distance)
                del counter[previous_instruction]
                continue
            # we need to find the largest new instruction

            # We need to find a new instruction to go to that is the max distance from the previous one

            max_distance = 0
            new_ch = ''
            for ch in counter:
                test_distance = self.get_distance_between_points(previous_instruction, ch)
                if test_distance > max_distance:
                    max_distance = test_distance
                    new_ch = ch


            previous_instruction = new_ch
            distance += max_distance

        return distance







    def get_distance_between_points(self, point1, point2):
        previous_distance = self.red_distance[point1]
        current_distance = self.red_distance[point2]
        if point1 == point2:
            distance = len(self.red_distance)
        elif previous_distance < current_distance:
            distance = current_distance - previous_distance
        else:
            distance = len(self.red_distance) - previous_distance + current_distance

        return distance









robot = RobotPath(Path(__file__).with_name("input.txt").read_text())

print(robot.get_program_distance())

print(robot.get_maximum_program_distance())