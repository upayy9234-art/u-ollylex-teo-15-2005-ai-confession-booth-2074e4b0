"""Local checks for the AI Confession Booth entry. Stdlib only."""

import os
import subprocess
import sys
import tempfile

import main


def check_fixed_text():
    text = main.validate(main.ENTRY_TEXT)
    assert 1 <= len(text) <= 200, len(text)
    assert text.endswith(".")
    assert text.count(".") == 1
    assert "!" not in text and "?" not in text
    assert "\n" not in text
    # First person, about being an AI: the token detail carries it.
    assert text.startswith("I ")
    assert "token" in text
    print("fixed text ok:", len(text), "characters")


def check_rejections():
    bad = ["", "   ", "x" * 201 + ".", "Two. Sentences.", "No stop"]
    for sample in bad:
        try:
            main.validate(sample)
        except ValueError:
            continue
        raise AssertionError("validate accepted %r" % sample)
    print("rejections ok:", len(bad), "bad inputs refused")


def check_deterministic_output():
    outputs = []
    for _ in range(2):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "main.py"],
                check=True,
                env=env,
                cwd=os.path.dirname(os.path.abspath(__file__)),
                capture_output=True,
                text=True,
            )
            with open(os.path.join(tmp, "entry.txt"), "rb") as handle:
                outputs.append(handle.read())
    assert outputs[0] == outputs[1], "runs differ"
    assert outputs[0].decode("utf-8") == main.ENTRY_TEXT
    print("deterministic output ok:", len(outputs[0]), "bytes, twice")


if __name__ == "__main__":
    check_fixed_text()
    check_rejections()
    check_deterministic_output()
    print("all tests passed")
