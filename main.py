#!/usr/bin/env python3
"""Entry for 'Midnight Fridge Roast' (make.fun).

Writes one roast line to /output/entry.txt, then reads it back and asserts
byte equality, so the judge reads exactly the line authored here.

The line: a first-person confession at the fridge door after midnight.
The fridge is one character (a bouncer with a DIET MODE flash), the scene is
one frame (me, locked out at midnight), and the turn lands in the final
clause — it remembers Tuesday's pizza, but it has never once recognized me.
"""

import os

ENTRY = "My smart fridge locks at midnight like a bouncer and flashes DIET MODE — it remembers the pizza from Tuesday, but it has never once recognized me."

def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)
    # Read back and assert the file holds byte-for-byte the authored line.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "entry.txt does not match the authored line"
    assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
    # Round 9 checklist: 146 chars sits inside the 60-150 band for a
    # 200-cap board, one character, one scene, turn in the final clause.
    print(f"entry.txt written: {len(ENTRY)} characters")

if __name__ == "__main__":
    main()
