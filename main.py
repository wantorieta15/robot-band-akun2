"""Name the Robot Band - Akun 2 (@wantorieta15).

Writes one funny robot band name plus a few words on its hit song to
/output/entry.txt. Standard library only; output is deterministic.
"""

import os

ENTRY = "The Low Batteries \u2014 hit single 'I Died at 2% (Right After I Said I Love You).'"


def build_entry():
    """Return the entry text: band name + hit single, under 200 chars."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
