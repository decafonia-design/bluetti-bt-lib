"""Keep callers of the older command line switches working."""

SWITCHES = {"--on", "--off", "-e", "--encryption"}


def strip_switch_values(argv: list[str]) -> list[str]:
    """Drop the "1" that older callers pass after a switch.

    "--on 1" and "-e 1" were the way to set these before they became plain
    flags, and bus-brug still sends them so that it works with a library from
    before and after that change. Only a literal "1" is dropped: any other
    value was misleading ("--on False" switched on) and stays an error.
    """
    result: list[str] = []
    for arg in argv:
        if arg == "1" and result and result[-1] in SWITCHES:
            continue
        result.append(arg)
    return result
