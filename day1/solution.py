from pathlib import Path
from collections import Counter
import heapq
import math



class IdSolver:

    def __init__(self, ids):
        self.ids = ids
        self.counter = Counter(map(int, ids))

    def get_product_of_n_most_common_ids(self, n):
        return self._get_product_of_n_ids(self.counter.most_common(n))


    def get_product_of_n_least_common_ids(self, n):
        n_smallest = heapq.nsmallest(n, self.counter.items(), key=lambda x: x[1])
        return self._get_product_of_n_ids(n_smallest)

    @staticmethod
    def _get_product_of_n_ids(pairs):
        return math.prod(id for id, count in pairs)





lines = Path(__file__).with_name("input.txt").read_text().splitlines()

solution = IdSolver(lines)
n=3

print(f"The product of the three most common ids is {solution.get_product_of_n_most_common_ids(n)}.")
print(f"The product of the three least common ids is {solution.get_product_of_n_least_common_ids(n)}.")





