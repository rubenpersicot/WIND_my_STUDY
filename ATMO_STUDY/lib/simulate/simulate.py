from box import *
from study_manager_writer import add_prepro_case, add_run_case


def simulate():
    box()
    add_prepro_case(name + ".med")
    # add_run_case(0)
    # angles = [10 * k for k in range(19)]
    # for theta in angles:
    #     add_run_case(theta)
    for theta in [0, 180]:
        add_run_case(theta)

if __name__ == "__main__":
    simulate()
