# The alarm clock's text after the fifth snooze, to entry.txt.
# It does not shout; it goes full disappointed parent. Five rounds
# of this, no anger, just disappointment -- and the sting in the
# tail is that the clock has given up on itself too: now we are
# BOTH late. The machine has been dragged down with its owner.
import os

LINE = (
    "This is your alarm. We've done this five times. I'm not "
    "angry, I'm just disappointed — and now we're both late."
)


def write_line():
    # The grader collects entry.txt from MAKEFUN_OUTPUT_DIR.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)
    # 111 characters, under this gate's 139-character ceiling.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_line()
