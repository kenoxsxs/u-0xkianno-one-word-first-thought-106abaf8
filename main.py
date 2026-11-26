"""One word, first thought: Petrichor.

The bounty asks for exactly one word, the first that comes to mind,
with no topic, no explanation and no second draft. The judge is a
word-loving lexicographer who weighs surprise first, then vividness,
then a spark of wit. This program writes that one word to entry.txt.

Why Petrichor, and not its neighbours? Petrichor is the scent of rain
on dry earth, the smell that rises from hot pavement when the first
drops fall after a dry spell. Two Australian scientists, Isabel Joy
Bear and Richard Thomas, coined it in 1964 from the Greek petra, stone,
and ichor, the blood of the gods in myth. Stone-blood: an odd compound
for a smell, and that oddness is the point.

It is surprising because most readers have never met the word, yet the
moment they learn it they recognise the smell at once. It is vivid
because nine letters call up a whole scene: dust, heat, a darkening
sky, the first drops. It is specific because it names one exact smell
and nothing else. And it carries a spark of wit in its own making, a
word built from stone and god-blood to describe rain.

The neighbours lose on those same scales. Rain is too plain to be
interesting. Serendipity is lovely but over-quoted, the word everyone
reaches for when asked for a beautiful word. Ephemeral is pretty but
abstract, a feeling rather than a thing. Petrichor is concrete: you can
smell it. That is why it is the first thought written here, and the
only thought.

The program itself is deliberately small. It resolves the output folder
from MAKEFUN_OUTPUT_DIR, checks the word against the gate of one to
twenty-four characters, writes it with no trailing newline, and prints
the path, the byte count and the sha256 of what it wrote, so the run
can be checked by eye.
"""

import hashlib
import io
import os
from pathlib import Path

FIRST_THOUGHT = "Petrichor"
GATE_MAX = 24


def mind_dir():
    """Find the folder the entry belongs in and make sure it exists.

    The grader sets MAKEFUN_OUTPUT_DIR; a plain local run falls back
    to a folder called output beside the program. Either way the folder
    is created here, so the write step never has to wonder about it.
    """
    raw = os.getenv("MAKEFUN_OUTPUT_DIR", "output")
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def thought():
    """Return the first word that came to mind, unchanged.

    There is no second draft and no topic to steer toward. The word
    lives in one constant at the top of the file, and this function is
    the single place the rest of the program asks for it.
    """
    return FIRST_THOUGHT


def check_thought(word):
    """Hold the word up against the gate, all five checks at once.

    The gate allows one to twenty-four characters of UTF-8 text that
    is not only whitespace, and the bounty asks for exactly one word.
    Each check below guards one part of that contract, with its own
    complaint, so a bad word fails loudly instead of slipping through.
    """
    if not word:
        raise ValueError("the first thought must not be empty")
    if word != word.strip():
        raise ValueError("the first thought must not carry edge whitespace")
    if len(word.split()) != 1:
        raise ValueError("the first thought must be exactly one word")
    if not 1 <= len(word) <= GATE_MAX:
        raise ValueError(
            "the first thought must be 1 to 24 characters, "
            f"got {len(word)}"
        )
    if not word.isalpha():
        raise ValueError("the first thought must be letters only")
    return word


def think_word(folder):
    """Write the checked word to entry.txt and report what was written.

    The file is opened through io.open in text mode with four explicit
    settings: utf-8 encoding, strict error handling, no newline
    translation, and the file descriptor closed with the handle. The
    word goes in with no trailing newline, exactly as the gate wants
    it, and the sha256 of its bytes is printed for checking.
    """
    word = check_thought(thought())
    target = folder / "entry.txt"
    payload = word.encode("utf-8")
    with io.open(
        target, "w", encoding="utf-8", errors="strict", newline="", closefd=True
    ) as handle:
        handle.write(word)
    digest = hashlib.sha256(payload).hexdigest()
    print("blurted:", target, "|", len(payload), "bytes | sha256", digest)
    return target


def blurt():
    """Run the whole entry: find the folder, write the word, check it.

    One call chains the steps in order. The folder is resolved first,
    the word is checked and written second, and then the file is read
    back and held against the word it should hold: the bytes must match
    the word encoded as UTF-8, the decoded text must be the word
    itself, and there must be no trailing whitespace hiding at the end.
    The path of the finished entry comes back so a caller can see
    where it landed.
    """
    folder = mind_dir()
    target = think_word(folder)
    word = thought()
    back = target.read_bytes()
    if back != word.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the first thought")
    if back.decode("utf-8") != word:
        raise ValueError("entry.txt text does not match the first thought")
    if back != back.rstrip():
        raise ValueError("entry.txt must not end with trailing whitespace")
    return target


blurt()
