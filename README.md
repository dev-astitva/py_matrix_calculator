# Matrix Calculator

A dark Streamlit calculator for real matrices up to 10 × 10. Start with the example or paste spreadsheet cells into A and B. Use a new line or semicolon for each row. Separate values with spaces, commas or tabs. Click outside the editor or press Ctrl + Enter to update the result.

Choose addition, subtraction, multiplication, transpose, trace, determinant, cofactor, classical adjoint or inverse. Use fractions like 1/3 or decimals like -0.25. Each input value can have up to 48 characters. Results keep exact fractions even when the decimal preview is on.

Use **Saved matrices** to keep named copies during the current session. Refreshing clears them. Download exact CSV files before leaving. When importing fractions in a spreadsheet, choose text format to avoid date conversion.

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
