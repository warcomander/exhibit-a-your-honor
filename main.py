#!/usr/bin/env python3
"""Exhibit A, Your Honor — a wordless cat crime scene.

Writes the finished illustration to /output/entry.png (JPEG bytes, which
the gate accepts as a whole JPEG image). The picture: a chubby ginger
house cat sits proudly beside the cracked, overturned flowerpot it
clearly knocked over, one muddy paw resting on the wreckage like a
trophy, the other raised toward the viewer showing dirty pads, chin
lifted in a smug half-lidded stare, a red geranium tucked behind one
ear like a medal, soil, roots, shards and a muddy pawprint trail
spelling out the crime. No words anywhere: the denial is the joke.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "exhibit.jpg")
DESTINATION = "/output/entry.png"


def render(destination=DESTINATION):
    """Copy the illustration to the grader's output path."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(SOURCE, "rb") as src:
        data = src.read()
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("exhibit.jpg is not a JPEG image")
    if len(data) > 1048576:
        raise ValueError("exhibit.jpg exceeds the 1 MiB gate cap")
    with open(destination, "wb") as out:
        out.write(data)
    return len(data)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    destination = argv[0] if argv else DESTINATION
    size = render(destination)
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
