# Imports necessary packages
from matplotlib import pyplot as plt
from utils.lin_reg import lin_reg
import math


# Visualize results as graph
def visualize(
    lines_x: list[list],
    lines_y: list[list]
):

    # Stores the size of Ys and Xs
    xs_length = len(lines_x)
    ys_length = len(lines_y)

    # Checks if Ys and Xs are not the same
    if xs_length != ys_length:
        raise ValueError("Number of Xs should be the same as the number of Ys")

    # Creates figures
    fig, ax = plt.subplots(figsize=(7, 4))
    fig, (ax2, ax3) = plt.subplots(1, 2, figsize=(7, 4))

    # Draws scattered points
    scatter_points(ax, lines_x, lines_y)

    # Draws avg line
    avg_line = plot_avg_line(ax2, lines_x, lines_y)

    # Draws log-log
    plot_log_log(ax3, avg_line)

    # Showcases the graph
    plt.show()


# Draws dots (x, y) for each position in each line provided
def scatter_points(ax, xs: list[list], ys: list[list]):

    # Stores lines with their y=kx+m
    # Will be used for ax.legend()
    data_list = [[], []]

    # Add lines to the data_list
    for i in range(len(xs)):

        # Creates a dots in every (x, y) positions instead of a complete line
        points = ax.scatter(xs[i], ys[i])

        # Calculates k and m for the line
        k, m = lin_reg(xs[i], ys[i])

        # Adds the data to data_list
        data_list[0].append(points)
        data_list[1].append(f"y = {k}x + {m}")

    # Creates a box that showcases y=kx+m where k and m are known
    ax.legend(data_list[0], data_list[1])

    # Adds titles to the graph
    ax.set_title(f"{len(xs)} separate runs for 3-sum")
    ax.set_xlabel(f"List sizes in range 1 to {len(xs[0])}")
    ax.set_ylabel("Run times with random lists")


# Draws a graph for the avg line
def plot_avg_line(ax, xs: list[list], ys: list[list]):

    # Stores the length of xs = ys means how many lines
    number_of_lines = len(xs)
    size_of_list = len(xs[0])

    # Stores the data for the avg line
    # [0] = X | [1] = Y
    avg_line = [xs[0], []]

    # Adds Ys from each line into avg_line
    for i in range(number_of_lines):

        # For every item in list (y in list)
        for j in range(len(xs[i])):

            # Adds Y to the empty list until it reaches size_of_list
            if len(avg_line[1]) != size_of_list:
                avg_line[1].append(ys[i][j])

            # Adds the value of Y into the Y list for the avg line
            avg_line[1][j] += ys[i][j]

    # Divides every Y value by number_of_lines to get the avg value
    for i in range(size_of_list):
        avg_line[1][i] /= number_of_lines

    # Draws the avg line
    draw, = ax.plot(avg_line[0], avg_line[1])

    # Calculates K and M for the line
    k, m = lin_reg(avg_line[0], avg_line[1])

    # Crates a box that showcases y=kx+m where k and m are known
    ax.legend([draw], [f"y = {k}x + {m}"])

    # Add labels to the graph
    ax.set_title("Running times for O(n^2) algorithms")
    ax.set_xlabel(f"List sizes in range 1 to {size_of_list}")
    ax.set_ylabel("Average time of 3 runs with random lists")

    # Returns the avg_line data
    return avg_line


# Draws a graph for log_log
def plot_log_log(ax, avg_line):

    # Creates x and y for the log-log line
    log_x = [math.log(x) for x in avg_line[0]]
    log_y = [math.log(y) for y in avg_line[1]]

    # Draws the line
    points = ax.scatter(log_x, log_y)

    # Calculates k and m
    k, m = lin_reg(log_x, log_y)

    # Draw a line
    ax.plot(log_x, [k * x + m for x in log_x])

    # Creates a box that showcases y=kx+m
    ax.legend([points], [f"y = {k}x + {m}"])

    # Add labels to the graph
    ax.set_title("Log-log plots for O(n^2) algorithms")
    ax.set_xlabel("Log2 of lists sizes")
    ax.set_ylabel("Log2 of sorting times")
