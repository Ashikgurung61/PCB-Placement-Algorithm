import time
from Test_placement_solver_ver2 import validate_placement
from plot import plot_and_save_placement
from algorithm import solve

# ---------------- Main ---------------- #
if __name__ == '__main__':
    start_time = time.perf_counter()
    final_placement = solve()
    end_time = time.perf_counter()

    print(f"Solver finished in: {end_time - start_time:.6f} seconds")

    is_valid = validate_placement(final_placement)
    if is_valid:
        print("\nThis placement is fully valid.")
        plot_and_save_placement(final_placement, filename="output.png")
    else:
        print("\nThis placement is INVALID.")
