import streamlit as st

from .matrices import parse, serialize, shape
from .operations import BINARY, OPERATIONS, calculate

EXAMPLES = {"A": "2  1  3\n0  4  1\n1  2  5", "B": "1  0  2\n3  1  0\n2  1  1"}
FORMULAS = ["A + B", "A − B", "A × B", "Aᵀ", "tr(A)", "det(A)", "C(A)", "adj(A)", "A⁻¹"]
SYMBOL = dict(zip(OPERATIONS, FORMULAS))
HINT = {
    "Addition": "Add corresponding entries of two matrices of the same size.",
    "Subtraction": "Subtract each entry of B from the matching entry of A.",
    "Multiplication": "Each entry is the dot product of a row of A and a column of B.",
    "Transpose": "Turn the rows of A into columns.",
    "Trace": "Sum the entries along the main diagonal.",
    "Determinant": "A zero determinant means the matrix has no inverse.",
    "Cofactor": "Each entry is the signed determinant after removing its row and column.",
    "Adjoint": "Transpose the cofactor matrix to get the classical adjoint.",
    "Inverse": "Divide the adjoint by the determinant to find the inverse.",
}
state = st.session_state


def replace(values):
    state.update(values)


def swap():
    state.A, state.B = state.B, state.A


def editor(name):
    raw = st.text_area(f"Matrix {name}", key=name, height=132, placeholder="1  2\n3  4")
    try:
        matrix = parse(raw, name)
        st.caption(shape(matrix))
        return matrix
    except ValueError as error:
        st.caption(str(error))
        return None


def display(matrix, decimals=False):
    def number(x):
        return format(float(x), ".7g") if decimals else str(x)

    rows = "".join("<tr>" + "".join(f"<td>{number(x)}</td>" for x in row) + "</tr>"
                   for row in matrix)
    st.html(f'<div class="scroll"><div class="brackets"><table>{rows}</table></div></div>')


def result_panel(operation, a, b):
    st.markdown(f"#### {SYMBOL[operation]}")
    st.caption(HINT[operation])
    if a is None or (operation in BINARY and b is None):
        st.info("Complete the inputs to see the result.")
        return None
    try:
        result = calculate(operation, a, b)
    except ValueError as error:
        st.warning(str(error))
        return None
    scalar = not isinstance(result, list)
    matrix = [[result]] if scalar else result
    decimals = st.toggle("Show decimals", key="decimals")
    try:
        display(matrix, decimals)
    except OverflowError:
        st.caption("Too large for decimals. Showing exact values.")
        display(matrix)
    st.caption(("Scalar" if scalar else shape(matrix)) + "  ·  " +
               ("Decimal preview" if decimals else "Exact result"))
    raw = serialize(matrix)
    if not scalar:
        left, right = st.columns(2)
        for col, name in zip((left, right), "AB"):
            col.button(f"Use as {name}", on_click=replace, args=({name: raw},),
                       disabled=any(len(str(x)) > 48 for row in matrix for x in row),
                       use_container_width=True)
    st.download_button("Download exact CSV", serialize(matrix, ","), "result.csv",
                       "text/csv", use_container_width=True)
    return matrix


def saved_panel(options):
    with st.expander(f"Saved matrices  ·  {len(state.saved)}"):
        st.caption("Saved in this tab until you refresh or close it. CSV downloads keep exact fractions.")
        with st.form("save"):
            source = st.selectbox("Save from", list(options))
            name = st.text_input("Matrix name", max_chars=40).strip()
            if st.form_submit_button("Save matrix"):
                if not name or name in state.saved:
                    st.error("Choose a new, non-empty name.")
                elif options[source] is None:
                    st.error("Complete the selected matrix first.")
                elif any(len(str(x)) > 48 for row in options[source] for x in row):
                    st.error("An entry exceeds 48 characters. Download the CSV instead.")
                else:
                    state.saved[name] = serialize(options[source])
                    st.rerun()
        if state.saved:
            choice = st.selectbox("Load a saved matrix", list(state.saved))
            raw = state.saved[choice]
            display(parse(raw))
            left, right, remove = st.columns(3)
            for col, key in zip((left, right), "AB"):
                col.button(f"Load into {key}", on_click=replace, args=({key: raw},))
            if remove.button("Remove"):
                del state.saved[choice]
                st.rerun()


def workspace():
    for name, value in EXAMPLES.items():
        state.setdefault(name, value)
    state.setdefault("saved", {})
    st.html('<div class="brand"><b>[ ∷ ]</b> &nbsp; MATRIX CALCULATOR</div>')
    left, right = st.columns([1.35, 1], gap="large")
    with left:
        operation = st.selectbox("Operation", list(OPERATIONS), index=2,
                                 format_func=lambda x: f"{x}     ·     {SYMBOL[x]}")
        binary = operation in BINARY
        if not binary:
            state.B = state.B
        st.caption("Paste rows from a spreadsheet or separate values with spaces or commas. Use a new line per row.")
        if binary:
            col_a, col_b = st.columns(2)
            with col_a:
                a = editor("A")
            with col_b:
                b = editor("B")
        else:
            a, b = editor("A"), None
        buttons = st.columns(3 if binary else 2)
        if binary:
            buttons[0].button("Swap A ⇄ B", on_click=swap,
                              use_container_width=True)
        buttons[-2].button("Example", on_click=replace, args=(EXAMPLES if binary else {"A": EXAMPLES["A"]},),
                           use_container_width=True)
        buttons[-1].button("Clear", on_click=replace, args=({"A": "", "B": ""} if binary else {"A": ""},),
                           use_container_width=True)
        st.caption("Up to 10 × 10  ·  Integers, decimals or fractions  ·  Ctrl + Enter to apply edits")
    with right, st.container(border=True):
        st.html('<div class="live">● &nbsp; RESULT</div>')
        result = result_panel(operation, a, b)
    options = {"A": a, "B": b} if binary else {"A": a}
    saved_panel({**options, "Result": result})
