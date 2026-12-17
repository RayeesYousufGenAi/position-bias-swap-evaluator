import unittest
from app_mod import evaluate_position_consistency
class T(unittest.TestCase):
    def test_swap(self):
        res = evaluate_position_consistency(['A', 'B'], ['B', 'B'])
        self.assertEqual(res['consistency_rate'], 0.5)
if __name__ == '__main__': unittest.main()
