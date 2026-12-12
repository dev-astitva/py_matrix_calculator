import re
from fractions import Fraction


def parse(text, name="A"):
    rows = [r.strip() for r in text.replace(";", "\n").splitlines() if r.strip()]
    if not rows:
        raise ValueError(f"Enter a matrix in {name} to see the result.")
    if len(rows) > 10:
        raise ValueError(f"{name} can have up to 10 rows.")
    matrix = []
    for i, row in enumerate(rows, 1):
        if re.search(r"^,|,\s*,|,$", row):
            raise ValueError(f"{name}, row {i} has an empty cell.")
        cells = row.replace(",", " ").split()
        if len(cells) > 10:
            raise ValueError(f"{name} can have up to 10 columns.")
        if matrix and len(cells) != len(matrix[0]):
            raise ValueError(f"{name}, row {i} needs {len(matrix[0])} entries.")
        values = []
        for j, cell in enumerate(cells, 1):
            if len(cell) > 48 or not re.fullmatch(r"[+-]?(?:\d+/\d+|\d+\.?\d*|\.\d+)", cell):
                raise ValueError(f"Check {name}, row {i}, column {j}. Try 2, -0.5 or 1/3.")
            try:
                values.append(Fraction(cell))
            except ZeroDivisionError:
                raise ValueError(f"{name}, row {i}, column {j} divides by zero.") from None
        matrix.append(values)
    return matrix


def serialize(matrix, separator=" "):
    return "\n".join(separator.join(map(str, row)) for row in matrix)


def shape(matrix):
    return f"{len(matrix)} × {len(matrix[0])}"
