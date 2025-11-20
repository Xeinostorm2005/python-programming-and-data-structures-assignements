# Import necessary packages
from utils.visualize import visualize
from utils.color import color
from utils.generate import generate_list, generate_random_list
from threesum import threesum_brute
from time import time

# Database for message, Flake8 hates long messages...
messages = {
    "step1": "Step 1: Generating random 'n' values between 250 and 520...",
    "step1_completed": "Completed: Random n-values generated!",
    "step2": "Step 2: Generating x-axis points (from 1 to {size})...",
    "step2_completed": "Completed: X-axis points generated!",
    "preparing_lst": "[Attempt {amt}/{amts}] Preparing list {curlst}/{lst}..."
}


# Does experiment I
def experiment_i(attempts: int = 3, size: int = 15):

    # Generates n from the range 250 to 520
    print("\n\n" + color(messages["step1"], "0; 200; 200"))
    list_of_random_n = generate_random_list(size, 250, 520)
    print(list_of_random_n)
    print(color(messages["step1_completed"], "0; 255; 0") + "\n")

    # Generates a list from 1 to 15
    print(color(messages["step2"].format(size=size), "0; 200; 200"))
    list_of_x_points = generate_list(1, size + 1)
    print(color(messages["step2_completed"], "0; 255; 0"))

    # Stores x and y points
    points = [list(), list()]

    # Attempts the same thing 3 times to get different lines
    print(f"\nStarting experiment with {attempts} attempts...\n")
    for i in range(attempts):

        print(
            color(
                f"Attempt {i + 1}/{attempts}: Starting brute-force runs\n",
                "0; 200; 200"
            )
        )
        # Stores timestamps
        timestamps = []

        # Brute forces 15 times
        for ii in range(size):

            # Stores start time
            start_timestamp = time()

            # Generate a list of 15 numbers within the interval -10n and 10n
            gen_list = generate_random_list(list_of_random_n[ii])

            # Brute force throw the list
            threesum_brute(gen_list)

            # Finished timestamp
            end_timestamp = time() - start_timestamp

            # Adds the complete time to the timestamps list
            timestamps.append(end_timestamp)

        # Sorts timestamps
        timestamps.sort()

        # Adds the X and Y to points for each line
        points[0].append(list_of_x_points)
        points[1].append(timestamps)

        print(color(f"Completed: Attempt {i + 1}/{attempts}\n", "0; 255; 0"))

    # Visualize the results
    visualize(
        lines_x=points[0],
        lines_y=points[1],
    )


try:
    experiment_i(size=15)
except KeyboardInterrupt:
    print("\nThank you for using my program!! byeee!!")
