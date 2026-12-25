"""Late again, blamed on punctuality itself (revised). Finisher pass: output verified deterministic.

Fresh angle, deliberately unlike an alarm joke: the bus betrayed
the routine by arriving on time.
"""
import os

EXCUSE = ("Sorry I'm late: the bus arrived on time, which caught us both "
          "off guard, so I waved it off to protect our routine.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()  # deterministic entrypoint
