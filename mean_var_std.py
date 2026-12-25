import numpy as np


def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers, dtype=float).reshape((3, 3))

    def summarize(func):
        axis1 = func(matrix, axis=0).tolist()
        axis2 = func(matrix, axis=1).tolist()
        flattened = func(matrix).item()
        return [axis1, axis2, flattened]

    calculations = {
        "mean": summarize(np.mean),
        "variance": summarize(np.var),
        "standard deviation": summarize(np.std),
        "max": [
            np.max(matrix, axis=0).astype(int).tolist(),
            np.max(matrix, axis=1).astype(int).tolist(),
            int(np.max(matrix)),
        ],
        "min": [
            np.min(matrix, axis=0).astype(int).tolist(),
            np.min(matrix, axis=1).astype(int).tolist(),
            int(np.min(matrix)),
        ],
        "sum": [
            np.sum(matrix, axis=0).astype(int).tolist(),
            np.sum(matrix, axis=1).astype(int).tolist(),
            int(np.sum(matrix)),
        ],
    }

    return calculations