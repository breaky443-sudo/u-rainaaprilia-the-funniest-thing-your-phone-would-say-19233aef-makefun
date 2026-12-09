"""The funniest thing your phone would say.

Writes the joke, in the phone's own voice, to entry.txt in the
grader's output directory. Python 3.13 standard library only.
"""

import os
import tempfile

LINE = (
    "I have 14,000 photos of your ceiling. "
    "Either you're an artist or you keep dropping me."
)


def _out_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return wanted.strip() or "/output"


def _save(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return path


def main():
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    print(_save(LINE, _out_dir()))


if __name__ == "__main__":
    main()
