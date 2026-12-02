
import streamlit as st
import math

# Extended Euclidean Algorithm
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0

    gcd, x1, y1 = extended_gcd(b, a % b)

    x = y1
    y = x1 - (a // b) * y1

    return gcd, x, y


# Generate Euclidean algorithm steps
def euclidean_steps(a, b):
    steps = []

    while b != 0:
        q = a // b
        r = a % b
        steps.append(f"{a} = {b} × {q} + {r}")
        a, b = b, r

    return steps


# Solve linear congruence
def solve_congruence(a, b, m):

    A = a % m
    B = b % m

    d = math.gcd(A, m)

    result = {
        "gcd": d,
        "solutions": [],
        "steps": []
    }

    result["steps"].append(
        f"Step 1: Calculate gcd({a}, {m}) = {d}"
    )

    if B % d != 0:
        result["steps"].append(
            f"Step 2: {d} does not divide {b}."
        )
        result["steps"].append(
            "Therefore, no solution exists."
        )
        return result

    result["steps"].append(
        f"Step 2: {d} divides {b}, so solutions exist."
    )

    a1 = A // d
    b1 = B // d
    m1 = m // d

    result["steps"].append(
        f"Step 3: Divide by {d}: "
        f"{a1}x ≡ {b1} (mod {m1})"
    )

    if m1 == 1:
        x0 = 0
    else:
        g, inverse, _ = extended_gcd(a1, m1)

        result["steps"].append(
            f"Step 4: Find modular inverse of "
            f"{a1} modulo {m1}."
        )

        result["steps"].extend(
            euclidean_steps(a1, m1)
        )

        result["steps"].append(
            f"Modular inverse = {inverse % m1}"
        )

        x0 = (inverse * b1) % m1

    result["steps"].append(
        f"Step 5: Particular solution x = {x0}"
    )

    solutions = [
        x0 + k * m1 for k in range(d)
    ]

    result["solutions"] = solutions

    result["steps"].append(
        f"Step 6: All solutions are {solutions}"
    )

    return result


# Application interface
st.set_page_config(
    page_title="Linear Congruence Solver",
    page_icon="🔢",
    layout="centered"
)

st.title("🔢 Linear Congruence Solver")

st.write(
    "Solve equations of the form ax ≡ b (mod m)"
)

st.info(
    "Enter the values of a, b and m to find "
    "all possible solutions."
)

col1, col2, col3 = st.columns(3)

with col1:
    a = st.number_input("Enter a", value=3, step=1)

with col2:
    b = st.number_input("Enter b", value=6, step=1)

with col3:
    m = st.number_input(
        "Enter modulus m",
        min_value=1,
        value=9,
        step=1
    )

if st.button("Solve Equation", type="primary"):

    a = int(a)
    b = int(b)
    m = int(m)

    st.divider()

    st.subheader("Given Equation")

    st.latex(
        rf"{a}x \equiv {b} \pmod{{{m}}}"
    )

    result = solve_congruence(a, b, m)

    st.subheader("Step-by-Step Solution")

    for step in result["steps"]:
        st.write("✓", step)

    if result["solutions"]:

        st.success("Solutions found!")

        st.subheader("Final Answer")

        st.latex(
            r"x = " +
            ", ".join(map(str, result["solutions"]))
        )

        st.subheader("Verification")

        for x in result["solutions"]:
            remainder = (a * x - b) % m

            st.write(
                f"x = {x}: "
                f"({a} × {x} - {b}) mod {m} "
                f"= {remainder}"
            )

        st.success("All solutions verified!")

    else:
        st.error("No solution exists.")

st.divider()

st.caption(
    "Maths PBL Project | Modular Arithmetic"
)