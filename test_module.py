import unittest
import numpy as np
import mean_var_std


class UnitTests(unittest.TestCase):
    def test_calculate(self):
        data = [2, 6, 2, 8, 4, 0, 1, 5, 7]
        actual = mean_var_std.calculate(data)
        matrix = np.array(data, dtype=float).reshape(3, 3)

        expected = {
            'mean': [
                matrix.mean(axis=0).tolist(),
                matrix.mean(axis=1).tolist(),
                float(matrix.mean()),
            ],
            'variance': [
                matrix.var(axis=0).tolist(),
                matrix.var(axis=1).tolist(),
                float(matrix.var()),
            ],
            'standard deviation': [
                matrix.std(axis=0).tolist(),
                matrix.std(axis=1).tolist(),
                float(matrix.std()),
            ],
            'max': [
                matrix.max(axis=0).astype(int).tolist(),
                matrix.max(axis=1).astype(int).tolist(),
                int(matrix.max()),
            ],
            'min': [
                matrix.min(axis=0).astype(int).tolist(),
                matrix.min(axis=1).astype(int).tolist(),
                int(matrix.min()),
            ],
            'sum': [
                matrix.sum(axis=0).astype(int).tolist(),
                matrix.sum(axis=1).astype(int).tolist(),
                int(matrix.sum()),
            ],
        }

        self.assertEqual(set(actual.keys()), set(expected.keys()))
        for key in expected:
            self.assertEqual(len(actual[key]), 3)
            for i in range(2):
                for a, e in zip(actual[key][i], expected[key][i]):
                    self.assertAlmostEqual(a, e, places=7)
            self.assertAlmostEqual(actual[key][2], expected[key][2], places=7)

    def test_calculate_with_few_digits(self):
        self.assertRaisesRegex(
            ValueError,
            'List must contain nine numbers.',
            mean_var_std.calculate,
            [2, 6, 2, 8, 4, 0, 1, 5],
        )


if __name__ == '__main__':
    unittest.main()