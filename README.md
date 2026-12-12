# Matrix Calculator

A dark Streamlit calculator for real matrices up to 10 × 10. Start with the example or paste spreadsheet cells into A and B. Use a new line or semicolon for each row. Separate values with spaces, commas or tabs. Click outside the editor or press Ctrl + Enter to update the result.

Choose addition, subtraction, multiplication, transpose, trace, determinant, cofactor, classical adjoint or inverse. Use fractions like 1/3 or decimals like -0.25. Each input value can have up to 48 characters. Results keep exact fractions even when the decimal preview is on.

Use **Saved matrices** to keep named copies during the current session. Refreshing clears them. Download exact CSV files before leaving. When importing fractions in a spreadsheet, choose text format to avoid date conversion.

[Run locally](#run-locally) · [Deploy](#deploy) · [Algorithms](#algorithms-and-computational-cost) · [Python example](#use-the-math-functions-directly)

## How a calculation works

Try **Multiplication** with the built-in example. The first row of A is `2 1 3` and the first column of B is `1 3 2`. Their dot product gives the top-left entry of the result.

```math
\begin{bmatrix}2&1&3\\0&4&1\\1&2&5\end{bmatrix}
\begin{bmatrix}1&0&2\\3&1&0\\2&1&1\end{bmatrix}
=
\begin{bmatrix}11&4&7\\14&5&1\\17&7&7\end{bmatrix}
\qquad 2(1)+1(3)+3(2)=11
```

The app repeats this calculation for every row and column pair. Try **Swap A ⇄ B**. The first entry changes to 4 because the order of multiplication matters.

### From editor to result

```mermaid
flowchart TD
    Edit["Apply an edit or select an operation"] --> Parse["Parse A and any required B"]
    Parse --> Valid{"Valid entries and rows?"}
    Valid -->|No| Input["Show the problem below the editor"]
    Valid -->|Yes| Check{"Compatible dimensions?"}
    Check -->|No| Hint["Explain the required dimensions"]
    Check -->|Yes| Calc["Calculate with exact fractions"]
    Calc -->|Singular inverse| Warning["Explain why no inverse exists"]
    Calc -->|Success| Result["Keep the exact result"]
    Result --> Preview["Render fractions or decimals"]
    Result --> Export["Save, reuse or download"]
```

Streamlit reruns the Python script when you apply an edit or change a control. The selected operation determines whether the app reads one matrix or two. Switching to a single-matrix operation hides B and preserves its contents for later.

| File | Responsibility |
| --- | --- |
| [app.py](app.py) | Sets the page layout, loads the stylesheet and calls `workspace()`. |
| [functions/interface.py](functions/interface.py) | Builds the editors, selects the operation, manages session state and renders results. |
| [functions/matrices.py](functions/matrices.py) | Converts text to rectangular lists of fractions and serializes them for reuse or export. |
| [functions/operations.py](functions/operations.py) | Checks dimensions in `calculate()` and dispatches to the appropriate math function. |
| [.streamlit/config.toml](.streamlit/config.toml) and [style.css](style.css) | Define the dark theme, matrix brackets, scrollable output and narrow-screen layout. |

See [ARCHITECTURE.md](ARCHITECTURE.md) for the module overview.

### Input parsing and validation

The following inputs represent the same matrix. The parser converts semicolons to line breaks, skips blank lines, then splits each row into values.

```text
1/2   -2
3      0.25
```

```text
0.5,-2;3,1/4
```

- **Structure** — Each nonempty row must have the same number of entries. Repeated spaces are fine. An empty comma-separated cell such as `1,,3` is rejected.
- **Values** — Signed integers, finite decimal literals and fractions with a positive integer denominator are accepted. Expressions, scientific notation, complex numbers and zero denominators are rejected.
- **Limits** — Each editor accepts up to 10 rows, 10 columns and 48 characters per value. The parser identifies the affected row and, for invalid numbers, the column. Positions start at 1 in the UI.
- **Dimensions** — The app checks the selected operation after parsing. For example, a 2 × 3 matrix can multiply a 3 × 4 matrix to produce a 2 × 4 result. Those same inputs cannot be added.

## Algorithms and computational cost

The table counts arithmetic operations. For addition, subtraction and transpose, A has dimensions m × n. For multiplication, A is m × k and B is k × n. Square operations use an n × n matrix. The cost of arithmetic on large numerators and denominators varies with their size.

| Operation | Input requirement | Implementation | Time |
| --- | --- | --- | --- |
| Addition | Same shape | `add` pairs rows and adds corresponding entries. | O(mn) |
| Subtraction | Same shape | `sub` subtracts each entry of B from A. | O(mn) |
| Multiplication | Columns of A = rows of B | `mul` transposes B once, then computes row–column dot products. | O(mkn) |
| Transpose | Any valid shape | `transpose` groups columns into rows with `zip(*a)`. | O(mn) |
| Trace | Square | `trace` sums the main diagonal. | O(n) |
| Determinant | Square | `det` uses Gaussian elimination with row swaps. | O(n³) |
| Cofactor | Square | `cofac` evaluates one signed minor determinant per entry. | O(n⁵) |
| Classical adjoint | Square | `adjoint` transposes the cofactor matrix. | O(n⁵) |
| Inverse | Square, nonzero determinant | `inv` divides each entry of the classical adjoint by the determinant. | O(n⁵) |

Trace and determinant return a single number. The other seven operations return a matrix. The classical adjoint here is also called the **adjugate**.

### Determinant and row swaps

The determinant routine works on a copy of the input. At each diagonal position it finds the first nonzero pivot at or below that row. A row swap flips the determinant's sign. If the remaining column has no pivot, the determinant is zero.

For example, enter `0 2;3 4` and choose **Determinant**.

```math
\begin{bmatrix}0&2\\3&4\end{bmatrix}
\xrightarrow{\text{swap rows}}
\begin{bmatrix}3&4\\0&2\end{bmatrix}
\qquad \det(A)=(-1)(3)(2)=-6
```

For each row below a pivot, the algorithm subtracts a multiple of the pivot row to eliminate the current column. It updates only the entries to the right because later steps never read the eliminated positions. The signed product of the pivots gives the determinant.

### Worked example — cofactor, adjoint and inverse

Enter `1 2;3 4` in A. Switch between **Cofactor**, **Adjoint** and **Inverse** to follow the calculation.

1. Delete row i and column j to form a smaller matrix. Its determinant, multiplied by the alternating sign, gives the cofactor at that position.
2. Transpose the cofactor matrix to get the adjugate.
3. Divide the adjugate by the determinant, which is 1 × 4 − 2 × 3 = −2.

```math
A=\begin{bmatrix}1&2\\3&4\end{bmatrix}
\quad C=\begin{bmatrix}4&-3\\-2&1\end{bmatrix}
\quad \operatorname{adj}(A)=\begin{bmatrix}4&-2\\-3&1\end{bmatrix}
```

```math
A^{-1}=\frac{1}{-2}\operatorname{adj}(A)
=\begin{bmatrix}-2&1\\3/2&-1/2\end{bmatrix}
\qquad AA^{-1}=\begin{bmatrix}1&0\\0&1\end{bmatrix}
```

To verify this in the app, click **Use as B** on the inverse, then select **Multiplication**. A still contains the original matrix, so the result should be the identity matrix.

Two edge cases explain the checks in the code.

- For `1 2;2 4`, the second row is twice the first. The determinant is zero, so the inverse calculation stops before division.
- For a 1 × 1 matrix such as `3`, deleting the only row and column leaves an empty matrix. Its determinant is defined as 1, giving a cofactor of 1 and an inverse of 1/3.

**Why limit the input size?** The cofactor method makes the relationship between the operations easy to inspect. A 10 × 10 inverse requires 100 determinants of size 9 × 9, plus the original determinant. An elimination-based inverse would reduce the arithmetic cost to O(n³) for larger matrices.

## Precision, storage and export

The parser passes each numeric string directly to Python's `fractions.Fraction`. For instance, `0.1` becomes `1/10` and `0.2` becomes `1/5`. Their sum is exactly `3/10`. This also avoids rounding intermediate cofactors before computing an inverse.

| Control | What happens |
| --- | --- |
| **Show decimals** | Converts values to floating point for display with up to seven significant digits. The exact result remains available. |
| **Use as A / B** | Replaces the selected input with the exact matrix result. Scalar results do not have these buttons. |
| **Saved matrices** | Stores a named snapshot as text in `st.session_state`. Editing an input later leaves the snapshot unchanged. Names must be unique within the session. |
| **Download exact CSV** | Writes comma-separated values without headers. A fraction such as `1/3` stays in that form. A scalar exports as a single cell. |

A calculated fraction can grow beyond the 48-character input limit. In that case, the app prevents direct reuse and saving, but the CSV remains available. Session data is temporary and there is no database.

## Use the math functions directly

Run this example from the repository root. Calling `parse()` followed by `calculate()` applies the same input and dimension checks as the UI. The lower-level arithmetic helpers assume their inputs have already been validated.

```python
from functions.matrices import parse, serialize
from functions.operations import calculate

a = parse("1 2;3 4")
inverse = calculate("Inverse", a)
print(serialize(inverse))

product = calculate("Multiplication", a, inverse)
assert product == [[1, 0], [0, 1]]
```

Expected output

```text
-2 1
3/2 -1/2
```

[The test suite](tests/test_calculator.py) checks all nine operations, fractional arithmetic, CSV round trips, invalid inputs, singular matrices and the 1 × 1 inverse. It also uses Streamlit's `AppTest` to check warnings and confirm that B survives a switch to a single-input operation.

## Run locally

Use Python 3.12 from the repository root.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Run the tests with `python -m unittest discover -s tests`.

## Deploy

In [Streamlit Community Cloud](https://share.streamlit.io/), create an app from GitHub with repository `dev-astitva/py_matrix_calculator`, branch `main` and entry point `app.py`. Select Python 3.12 and deploy.

## Original calculator

The [version 1 folder](version1/) contains the original terminal program, command list, tutorial link and architecture notes. Install NumPy and run `python "version1/Matrix Calculator.py"` to use it.
