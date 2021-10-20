from probe import *
from study_manager_writer import add_case


def simulate():
    if probes_activation == "on":
        probe()
        add_case("on", "CASE_CONFIG", "off", name, "on", name + ".med")
    else:
        add_case("on", "CASE_CONFIG", "off", name, "on", name + ".med")


if __name__ == "__main__":
    simulate()
