from fractions import Fraction


def add(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


def sub(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(a, b)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    columns = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def det(a):
    m = [list(map(Fraction, row)) for row in a]
    result = Fraction(1)
    for i in range(len(m)):
        pivot = next((j for j in range(i, len(m)) if m[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            m[i], m[pivot] = m[pivot], m[i]
            result = -result
        result *= m[i][i]
        for j in range(i + 1, len(m)):
            if m[j][i]:
                factor = m[j][i] / m[i][i]
                for k in range(i + 1, len(m)):
                    m[j][k] -= factor * m[i][k]
    return result


def minor(a, i, j):
    return [row[:j] + row[j + 1:] for k, row in enumerate(a) if k != i]


def cofac(a):
    n = len(a)
    return [[(-1) ** (i + j) * det(minor(a, i, j)) for j in range(n)] for i in range(n)]


def adjoint(a):
    return transpose(cofac(a))


def inv(a):
    d = det(a)
    if not d:
        raise ValueError("The determinant is zero. This matrix has no inverse.")
    return [[x / d for x in row] for row in adjoint(a)]


BINARY = {"Addition": add, "Subtraction": sub, "Multiplication": mul}
OPERATIONS = {**BINARY, "Transpose": transpose, "Trace": trace, "Determinant": det,
              "Cofactor": cofac, "Adjoint": adjoint, "Inverse": inv}


def calculate(operation, a, b=None):
    if operation in BINARY:
        if b is None:
            raise ValueError("Enter matrix B.")
        if operation == "Multiplication":
            if len(a[0]) != len(b):
                raise ValueError(f"A has {len(a[0])} columns. Give B {len(a[0])} rows to multiply.")
        elif (len(a), len(a[0])) != (len(b), len(b[0])):
            raise ValueError("Give A and B the same number of rows and columns.")
        return BINARY[operation](a, b)
    if operation != "Transpose" and len(a) != len(a[0]):
        raise ValueError(f"{operation} needs a square matrix. Match the rows and columns of A.")
    return OPERATIONS[operation](a)
