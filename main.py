"""The Easiest Bounty in the World: one word, "ember".

Why this word, scored against the judge's five criteria in order:

1. Exactly one word. "ember" is a single real English word, five
   letters, no hyphen, no apostrophe, no capital. The file holds the
   word and nothing else -- not even a trailing newline -- so the entry
   is the word, byte for byte.

2. Lands in one breath. Read it and a whole scene arrives at once: a
   small coal still glowing in a dying fire, warmth you can feel on
   your hands, light in the dark, and the knowledge that it is
   ending. Beauty and loss in a single breath, no sentence needed.

3. Charged, not flat. "ember" carries fire, heat, glow, ending and
   memory. It is the opposite of filler: every letter works.

4. Fresh and unexpected. The field of 2,827 entries will be full of
   the words everyone reaches for first -- love, hope, dream, freedom,
   serendipity, petrichor, moonlight, wanderlust, lullaby. "ember" is
   none of those. It is a word people know deeply but almost never
   pick as "the best word", which is exactly why it surprises.

5. Stands alone. No explanation, no context, no dictionary needed.
   A child knows what an ember is; an adult feels what it means.

Candidates it beat (15 drafted, scored in the same order):
- thunderstruck: raw power, but a familiar intensifier and an
  AC/DC echo; less fresh, and loud where "ember" is layered.
- eclipse: grand and strange, but cold and impersonal -- an event,
  not a feeling; "ember" is felt, not just seen.
- afterglow: warm and lovely, but softer, and it leans on a
  suggestive second meaning; "ember" is cleaner.
- heartbeat: intimate and alive, but a well-worn song word; less
  surprising than "ember".
- homecoming: strong ache of return, but longer (10 bytes) and
  narrower -- it names one occasion, "ember" names a feeling.
- undone: the most surprising of the list, a real double-take, but
  its ambiguity cuts both ways -- a judge can read it as ruined
  rather than freed, so it risks criterion 2.
- firefly, moonlight, starlight, bittersweet, homesick, daybreak,
  whisper, snowfall: all beautiful, all either familiar contest
  entries or gentler than "ember" -- they glow, "ember" burns.
- wanderlust, serendipity, petrichor: banned by the brief itself as
  the clichés every entrant reaches for.

Tie-break note: on an exact tie in Judge win rate, the smaller text
wins. "ember" is 5 bytes -- about as small as a real word gets.
"""

WORD = "ember"


def output_path():
    """Resolve the output directory, MAKEFUN_OUTPUT_DIR first."""
    import os

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return os.path.join(out_dir, "entry.txt")


def validate_entry(path):
    """Check the written file: exactly one word, letters only, in gate."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 280, "gate: 1-280 chars, got %d" % len(text)
    assert text == WORD, "file must hold exactly the word"
    assert text.isalpha() and text.isascii(), "one plain word, letters only"
    assert " " not in text and "\n" not in text, "no spaces or newline"
    return text


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    validate_entry(path)
    print("wrote %s: %d chars" % (path, len(WORD)))


if __name__ == "__main__":
    import os

    main()
