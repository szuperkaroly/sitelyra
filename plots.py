
from io import BytesIO
from math import sin, pi

from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg


def generate_sine_plot():
    x = [i * 4 * pi / 399 for i in range(400)]
    y = [sin(value) for value in x]

    fig = Figure(figsize=(8, 4))
    ax = fig.subplots()

    ax.plot(x, y, color="royalblue", linewidth=2)
    ax.set_title("Sine Function")
    ax.set_xlabel("x")
    ax.set_ylabel("sin(x)")
    ax.grid(True, alpha=0.3)
    ax.set_aspect("equal", adjustable="box")

    output = BytesIO()
    FigureCanvasAgg(fig)
    fig.savefig(output, format="png", dpi=100)

    return output.getvalue()
