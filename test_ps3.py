# test_ps3.py
# Test TSP Solutions
# Created for CSI 480 @ Champlain College by David Kopec
import unittest
from ps3 import solution, path_cost
from parse_tsp import parse_tsp
import os


class TSPTestCase(unittest.TestCase):
    def check_path_valid(self, path, expected_length):
        self.assertEqual(len(path), expected_length) # correct length
        self.assertEqual(len(path), len(set(path))) # no duplicates

    def test_vt5(self):
        locations, distances = parse_tsp(os.path.dirname(os.path.realpath(__file__)) + "/data/vt5.tsp")
        sol = solution(locations, distances)
        print("VT5 Solution: ", sol)
        self.check_path_valid(sol.path, 5)
        pc = path_cost(sol.path, distances)
        print(f"Cost: {pc}")
        # Expect exact solution
        self.assertLess(pc, 5)

    def test_dj38(self):
        locations, distances = parse_tsp(os.path.dirname(os.path.realpath(__file__)) + "/data/dj38.tsp")
        sol = solution(locations, distances)
        print("DJ38 Solution: ", sol)
        self.check_path_valid(sol.path, 38)
        pc = path_cost(sol.path, distances)
        print(f"Cost: {pc}")
        # Expect reasonable solution (best known is 6656)
        self.assertLess(pc, 12000)
    
    def test_qa194(self):
        locations, distances = parse_tsp(os.path.dirname(os.path.realpath(__file__)) + "/data/qa194.tsp")
        sol = solution(locations, distances)
        print("QA194Solution: ", sol)
        self.check_path_valid(sol.path, 194)
        pc = path_cost(sol.path, distances)
        print(f"Cost: {pc}")
        # Expect reasonable solution (best known is 9352)
        self.assertLess(pc, 40000)

if __name__ == "__main__":
    unittest.main()
