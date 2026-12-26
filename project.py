import sympy as sp
import math
import numpy as np
import matplotlib.pyplot as plt

def format_number(value):
    if value == sp.oo:
        return "∞"
    if value == -sp.oo:
        return "-∞"

    return f"{float(value):.6g}"

def evaluate_polynomial(coefficients, x):
    total = 0
    degree = len(coefficients) - 1

    for coefficient in coefficients:
        total = total + coefficient * x ** degree
        degree = degree - 1

    return total

def build_expression(coefficients, symbol):
    expression = sp.Integer(0)
    degree = len(coefficients) - 1

    for coefficient in coefficients:
        expression = expression + coefficient * symbol ** degree
        degree = degree - 1

    return expression


def analyze_intervals(expression, symbol, critical_numbers):
    derivative = sp.diff(expression, symbol)

    if derivative == 0:
        print("The function is constant on all real numbers.")
        return

    if critical_numbers == sp.S.EmptySet:
        points = []
    elif isinstance(critical_numbers, sp.FiniteSet):
        points = sorted(critical_numbers)
    else:
        print("Could not list all critical numbers. Analysis incomplete.")
        return

    boundaries = [-sp.oo] + points + [sp.oo]
    signs = []

    for i in range(len(boundaries) - 1):
        left = boundaries[i]
        right = boundaries[i + 1]

        if left == -sp.oo and right == sp.oo:
            test_value = 0
        elif left == -sp.oo:
            test_value = right - 1
        elif right == sp.oo:
            test_value = left + 1
        else:
            test_value = (left + right) / 2

        sign = sp.sign(derivative.subs(symbol, test_value))
        signs.append(sign)

        if sign == 1:
            print(f"Increasing on: ({format_number(left)}, {format_number(right)})")
        elif sign == -1:
            print(f"Decreasing on: ({format_number(left)}, {format_number(right)})")
        else:
            print("Could not determine the sign on:",
                  sp.Interval.open(left, right))

    for i in range(len(points)):
        number = points[i]
        y_value = expression.subs(symbol, number)
        left_sign = signs[i]
        right_sign = signs[i + 1]

        if left_sign == 1 and right_sign == -1:
            print(f"Local maximum at ({float(number):.6g}, {float(y_value):.6g})")
        elif left_sign == -1 and right_sign == 1:
            print(f"Local minimum at ({float(number):.6g}, {float(y_value):.6g})")
        elif left_sign == right_sign and left_sign in (-1, 1):
            print("No local extremum at:", number)
        else:
            print("Could not classify:", number)

def find_absolute_extrema(expression, symbol, critical_numbers, a, b):
    if sp.diff(expression, symbol) == 0:
        print("Absolute maximum and minimum:", expression)
        print("Attained at every point in:", sp.Interval(a, b))
        return

    if critical_numbers == sp.S.EmptySet:
        points = []
    elif isinstance(critical_numbers, sp.FiniteSet):
        points = sorted(critical_numbers)
    else:
        print("Could not list all critical numbers. Analysis incomplete.")
        return

    candidates = [a, b]

    for number in points:
        if a < number < b:
            candidates.append(number)

    values = []

    for number in candidates:
        value = expression.subs(symbol, number)
        values.append(value)

    maximum = max(values)
    minimum = min(values)

    maximum_points = []
    minimum_points = []

    for i in range(len(candidates)):
        if values[i] == maximum:
            maximum_points.append(candidates[i])

        if values[i] == minimum:
            minimum_points.append(candidates[i])

    print("Absolute maximum:", format_number(maximum))
    print("At x =", ", ".join(format_number(p) for p in sorted(maximum_points)))

    print("Absolute minimum:", format_number(minimum))
    print("At x =", ", ".join(format_number(p) for p in sorted(minimum_points)))

def plot_polynomial(expression, symbol, a, b, critical_numbers):
    x_values = np.linspace(a, b, 500)
    numeric_function = sp.lambdify(symbol, expression, "numpy")

    y_values = []

    for x_value in x_values:
        y_values.append(numeric_function(x_value))

    fig, ax = plt.subplots()

    ax.plot(x_values, y_values, label=str(expression))

    endpoint_x = [a, b]
    endpoint_y = [numeric_function(a), numeric_function(b)]

    ax.scatter(
        endpoint_x,
        endpoint_y,
        color="black",
        label="Endpoints",
        zorder=3
    )

    if isinstance(critical_numbers, sp.FiniteSet):
        for number in sorted(critical_numbers):
            if a < number < b:
                point_x = float(number)
                point_y = float(expression.subs(symbol, number))

                ax.scatter(
                    point_x,
                    point_y,
                    color="red",
                    zorder=4
                )

                ax.annotate(
                    f"({point_x:.3g}, {point_y:.3g})",
                    xy=(point_x, point_y),
                    xytext=(8, 8),
                    textcoords="offset points"
                )

    ax.axhline(0, color="gray", linewidth=0.8)
    ax.axvline(0, color="gray", linewidth=0.8)

    ax.set_xlim(a, b)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Calculus Explorer — red dots: critical points")
    ax.grid(True, alpha=0.3)
    ax.legend()

    fig.savefig("polynomial_plot.png", dpi=200, bbox_inches="tight")
    print("Saved graph to polynomial_plot.png")

    plt.show()
    plt.close(fig)

def main():

    while True:
        try:
            text = input("Enter coefficients, highest power first: ")
            parts = text.split()

            if len(parts) == 0:
                print("Please enter at least one coefficient.")
                continue

            coefficients = []

            for part in parts:
                coefficients.append(float(part))

            break

        except ValueError:
            print("Please enter numbers separated by spaces.")

    while True:
        try:
            x = float(input("Enter x: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    result = evaluate_polynomial(coefficients, x)
    print("Result:", result)
    symbol = sp.Symbol("x")
    expression = build_expression(coefficients, symbol)

    first_derivative = sp.diff(expression, symbol)
    second_derivative = sp.diff(first_derivative, symbol)

    print("Function:", expression)
    print("First derivative:", first_derivative)
    print("Second derivative:", second_derivative)

    critical_numbers = sp.solveset(first_derivative, symbol, domain=sp.S.Reals)
    print("Critical numbers:", critical_numbers)
    analyze_intervals(expression, symbol, critical_numbers)
    while True:
        try:
            a = float(input("Enter interval start a: "))
            b = float(input("Enter interval end b: "))

            if not math.isfinite(a) or not math.isfinite(b):
                print("Please enter finite numbers.")
                continue

            if a >= b:
                print("The interval start must be less than the end.")
                continue

            break

        except ValueError:
            print("Please enter valid numbers.")

    find_absolute_extrema(expression, symbol, critical_numbers, a, b)
    plot_polynomial(expression, symbol, a, b, critical_numbers)

if __name__ == "__main__":
    main()
