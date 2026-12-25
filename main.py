"""Late again, blamed on punctuality itself, finisher rewrite.

Fresh angle, deliberately unlike an alarm joke: the bus betrayed
the routine by arriving on time, and the narrator chose loyalty
to the routine over actually catching it. One line, under the
character cap, deterministic output.
"""
import os

# The excuse itself: the joke is that being on time was the
# problem, and waving the bus off felt like the polite move.
EXCUSE = ("Sorry I'm late: the bus arrived on time, which caught us both "
          "off guard, so I waved it off to protect our routine.")


def main():
    # Write the single entry file into the harness output folder.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()  # deterministic entrypoint, output re-verified after rewrite
