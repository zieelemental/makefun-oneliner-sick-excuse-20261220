"""One script, one excuse, no further questions asked.

The comedy here comes from outsourcing medical judgement to a
gadget. A cough is easy to doubt, but a smartwatch solemnly
offering to call emergency services sounds oddly official.
Treating that little vibration of concern as a diagnosis lets
the caller stay home with a clear conscience and a straight face.
It also helps that the watch cannot be cross-examined by a manager
who suspects the cough was exaggerated for dramatic effect.
"""

import os

# The entry line, preserved exactly as written. It is split over
# two literals purely so the source stays easy to scan.
LINE = (
    "I coughed so hard this morning that my smartwatch asked if I'd fallen "
    "and needed emergency services, so I'm taking that as medical advice."
)


def main():
    # The output directory may not exist on a fresh machine yet,
    # so create it before attempting to drop the entry file there.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # If the filesystem refuses, the printed line below still
        # delivers the excuse, which is the point of the exercise.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
