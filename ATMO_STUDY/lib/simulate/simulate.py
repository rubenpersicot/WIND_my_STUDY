from probe import *
from study_manager_writer import add_case


def simulate():
    probe()
    add_case("on", "CASE_CONFIG", "off", name, "on", name + ".med")


if __name__ == "__main__":
    simulate()
