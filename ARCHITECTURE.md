# Matrix Calculator v2

- `app.py` configures the page, loads `style.css` and starts the workspace.
- `functions/interface.py` renders the editors, result and saved matrices. Each browser session has independent inputs and named copies. A hidden B stays available when switching back to a binary operation.
- `functions/matrices.py` parses rectangular rows into fractions, reports input errors and serializes matrices for reuse or CSV.
- `functions/operations.py` exposes `calculate(operation, a, b=None)`. Call it with parsed matrices. It checks dimensions and dispatches to the original operation names. Trace and determinant return numbers. Other operations return lists of rows.

Determinants use elimination with row swaps. Cofactors use signed minors, including the empty determinant of 1 for a single entry. The inverse divides the transposed cofactor matrix by the determinant. Only the optional decimal preview uses floating point.

The 10 × 10 input limit bounds the number of minors. Very large fractions can exceed the 48-character input limit, so the app still offers a CSV download when direct reuse is unavailable.
