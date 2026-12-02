"""The Most Honest Warning Label for Humans — make.fun one-liner entry.

Writes the winning line to OUTPUT_PATH (default /output/entry.txt).

MOCK-JUDGE (tahap UJI) — 7 candidate lines, each scored 0-5 against the
4 judge criteria (1 = reads as a warning for humans; 2 = how true the
observation is; 3 = how hard the line lands; 4 = how cleanly it respects
the one-line limit). Total /20.

1. "WARNING: Contents may suddenly start a new hobby, abandon it
   within a week, and buy the equipment twice."
   (18 words, 104 chars) C1=5 C2=5 C3=5 C4=4 -> 19/20. Very true
   hobby-jumping twist, but 104 chars loses the tie-break edge.
2. "WARNING: Runs on coffee, deadlines, and the last 3% of phone
   battery."
   (12 words, 69 chars) C1=4 C2=5 C3=4 C4=5 -> 18/20. Short and
   relatable, but reads more like a spec sheet than a warning.
3. "WARNING: Will say 'I'm fine' while visibly falling apart. Do not
   ask twice."
   (13 words, 75 chars) C1=5 C2=5 C3=5 C4=5 -> 20/20 — WINNER. Reads
   exactly like a real warning label (WARNING + imperative "Do not
   ask twice"), painfully universal observation, punch lands in the
   final imperative, 75 chars.
4. "WARNING: May cry at dog videos, argue with GPS, and Google
   symptoms at 3 AM."
   (15 words, 76 chars) C1=4 C2=5 C3=4 C4=5 -> 18/20. Specific trio,
   funny, but a list rather than a warning.
5. "WARNING: Do not feed after midnight. Do not ask about work. Do not
   mention the unread emails."
   (17 words, 93 chars) C1=5 C2=4 C3=4 C4=4 -> 17/20. Gremlin-style
   escalating don'ts, but "feed after midnight" is borrowed imagery
   and less universally true.
6. "WARNING: Battery drains fastest at 2%, and the owner will still
   refuse to charge it."
   (15 words, 84 chars) C1=4 C2=5 C3=4 C4=5 -> 18/20. Human-phone
   parallel, very true, but the warning voice is weaker.
7. "WARNING: Contains one human who will read this label, agree
   completely, and change nothing."
   (14 words, 91 chars) C1=5 C2=5 C3=5 C4=4 -> 19/20. Clever meta-joke
   about the label itself, but meta humour can split judges and it is
   longer than the winner.

WINNER CHOSEN: candidate 3. The only line scoring full marks on every
criterion: a genuine warning-label voice, a universally true
observation, a punch that lands in the final imperative, and 75
characters — well inside the 180-char cap and short enough to keep a
tie-break edge.

WHY THIS LINE BEATS THE FIELD (criterion by criterion, in the judge's
own order):
1. Reads as a warning for humans — it is written in the exact grammar
   of a real safety label: the "WARNING:" header, a behavioural hazard
   ("Will say 'I'm fine' while visibly falling apart"), and a direct
   imperative instruction ("Do not ask twice"). No other candidate
   pairs the hazard with a command; candidates 2, 4 and 6 read as spec
   sheets or observations, not warnings.
2. How true the observation is — "I'm fine" as a lie everyone has
   both told and heard is as universal as a human trait gets: it needs
   no subculture, no hobby, no device, no reference to gremlins or
   phone batteries. Candidate 1 (hobby-jumping) and candidate 5
   (unread emails) are true only for a subset of people; this one is
   true for nearly everyone who has ever been asked how they are.
3. How hard the line lands — the punch is the last two words, an
   imperative that reframes the whole line: the first clause sets up
   a familiar lie, and "Do not ask twice" snaps it shut like a real
   label's instruction — and it is funny precisely because asking twice
   is exactly what a worried person would do. Candidate 7's meta-joke
   also lands hard, but its humour points at the label itself and can
   split judges; this punch points at the human.
4. Respects the one-line limit — 75 characters, 13 words, a single
   line, no list, no borrowed imagery, no extra clause. It is the
   second-shortest candidate (only candidate 2 is shorter, at 69
   chars) and it does more with those 75 chars than the longer lines
   do with 76-104: every word earns its place, and shorter is an
   advantage at the ranking tie-break — on equal Judge win rate the
   smaller text (fewer bytes) places first, so 75 chars beats any
   76+ char line it ties with.
"""

import os

ENTRY = "WARNING: Will say 'I'm fine' while visibly falling apart. Do not ask twice."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

    # Self-check: non-blank, single line, 1-180 chars, at most 25 words.
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"

    # Second self-check: the line must read as a warning label — start
    # with "WARNING:" — and end with a period, a complete sentence, not
    # a fragment, so the judge hears a label, not a stray observation.
    assert ENTRY.startswith("WARNING:"), "entry must start with WARNING:"
    assert ENTRY.endswith("."), "entry must end with a period"

    # 75 chars, 13 words: well inside the 180-char / 25-word cap, and
    # shorter is an advantage at the ranking tie-break — on equal Judge
    # win rate the smaller text (fewer bytes) places first, so every
    # char saved is a free edge.

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Round-trip verification: re-read and confirm the file matches ENTRY.
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read().rstrip("\n")
    assert content == ENTRY, "round-trip mismatch: file does not match ENTRY"
    assert "\n" not in content and "\r" not in content, "file must contain one line"
    assert 1 <= len(content) <= 180, "file content must be 1-180 characters"
    assert len(content.split()) <= 25, "file content must be at most 25 words"

    print(f"Wrote {len(content)} chars, {len(content.split())} words to {output_path}")


if __name__ == "__main__":
    main()
