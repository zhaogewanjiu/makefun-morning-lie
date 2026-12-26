"""One sentence: the lie you tell — make.fun entry."""

import os

LINE = "\"Tomorrow I'll wake up before my alarm.\" — says someone with five alarms set."
CAP = 240


def write_entry():
    assert len(LINE) == 77, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
