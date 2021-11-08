from probe import *
from study_manager_writer import add_prepro_case, add_run_case


def simulate():
    probe()
    add_prepro_case(name + ".med")
    angles = [10 * k for k in range(3)]
    for theta in angles:
        add_run_case(theta)


if __name__ == "__main__":
    simulate()
