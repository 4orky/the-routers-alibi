"""The Router's Alibi -- a make.fun entry.

Thirteen one-line excuses were drafted by hand against the brief, each
given five marks out of ten, and the strongest one is written to
/output/entry.txt. The brief wants a single comedic line, at most 140
characters, spoken in the voice of a WiFi router explaining why it
dropped the connection at exactly the wrong moment: the joke has to be
the router's own excuse, land on a real turn, sound like a person with
a flimsy excuse rather than an error message, stay fresh, and need no
setup.

Scoring follows the judge's own order: on the subject, a surprising
turn, the router's personality, freshness, and how it lands cold.
Totals decide; a tie goes to the shorter line so the pick never depends
on run order.

Second pass: the draft winner scored 44/50 but never named the worst
moment outright -- it only implied the timing -- and the judge weighs
that first, so a line that names the moment beats one that does not.
The revision keeps the grudge and the snap ("This was that") and aims
them: "I waited for your biggest call" says when the router struck,
and "this was it" closes the wait in three words. The year stays
2019 and no invented count of years is claimed, so nothing in the
line can be caught out on arithmetic. The revised line runs
71 characters, inside the 1-140 gate.

One draft was swapped before scoring: a "turn it off and on again"
line sat too close to the oldest router joke there is, so it became
the 5GHz-sibling-rivalry draft instead. Nothing here copies a visible
entry."""

import os


TARGET = "/output/entry.txt"
GATE = (1, 140)
STOCK_PHRASES = ("turn it off and on again", "have you tried turning",
                 "as an ai", "blame the isp", "it's not you, it's me")
DIMENSIONS = ("subject", "twist", "voice", "fresh", "lands")
WINNER_TAG = "revenge-2019"
POLISHED = "You unplugged me in 2019. I waited for your biggest call \u2014 this was it."
DRAFTS = (
    ("revenge-2019", "You unplugged me once in 2019 and I never forgot. This was that.", (9, 9, 9, 8, 9)),
    ("blink-437", "I stayed awake 437 days straight and blinked once. You call it an outage; I call it a nap.", (8, 8, 9, 9, 8)),
    ("jealous-neighbor", "Your phone auto-joined the caf\u00e9 Wi-Fi yesterday. I saw it. I dropped you on purpose.", (9, 8, 9, 8, 8)),
    ("alibi-fridge", "I couldn't have dropped your call \u2014 I was in the kitchen having an existential crisis with the smart fridge.", (8, 9, 9, 9, 8)),
    ("job-interview", "I dropped you mid-interview because nothing says 'hire me' like fixing your own Wi-Fi on camera.", (10, 8, 8, 8, 9)),
    ("notice-me", "The worst moment is my favourite moment \u2014 it's the only time anyone in this house notices me.", (7, 10, 9, 9, 8)),
    ("plot-twist", "I did it for the plot \u2014 your meeting was boring and someone had to save it.", (7, 8, 8, 8, 9)),
    ("fifth-bar", "I plead the fifth bar of signal.", (6, 8, 7, 9, 7)),
    ("firmware-feelings", "I was updating my firmware, which is router for 'I need a minute to think about our relationship.'", (8, 8, 9, 8, 8)),
    ("microwave-scream", "Your microwave reheated pizza and screamed on my frequency mid-sentence. I did what anyone would do: I left.", (9, 7, 8, 7, 9)),
    ("asked-twice", "I heard 'Can you hear me now?' one too many times and snapped. My alibi is the toaster \u2014 ask him.", (8, 8, 9, 8, 8)),
    ("final-boss", "You were one hit from the final boss, so I dropped you \u2014 I couldn't watch you lose to a guy named xX_Slayer_Xx.", (9, 8, 8, 8, 8)),
    ("5ghz-fight", "5GHz and I had a fight about who carries this house. I lost, and so did your call.", (9, 8, 9, 9, 8)))


def score(entry):
    """Total the five marks; each must be an integer from 0 to 10."""
    tag, _line, marks = entry
    if len(marks) != len(DIMENSIONS):
        raise ValueError(tag + ": expected five marks, got " + str(len(marks)))
    for mark in marks:
        if not isinstance(mark, int) or mark < 0 or mark > 10:
            raise ValueError(tag + ": mark out of range: " + repr(mark))
    return sum(marks)


def vet(tag, line):
    """Refuse a line that breaks the gate or leans on a stock phrase."""
    if not line.strip():
        raise ValueError(tag + ": line is blank")
    if not GATE[0] <= len(line) <= GATE[1]:
        raise ValueError(tag + ": " + str(len(line)) + " chars, gate is 1-140")
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        if lowered.find(phrase) >= 0:
            raise ValueError(tag + ": stock phrasing: " + phrase)
    if "\n" in line:
        raise ValueError(tag + ": entry must be one line")


def pick(drafts):
    """Strongest total wins; a tie goes to the shorter line. Deterministic."""
    best = None
    best_rank = None
    for entry in drafts:
        tag, line = entry[0], entry[1]
        vet(tag, line)
        rank = (score(entry), -len(line))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best = entry
    return best[0], best[1]


def main():
    tag, _draft = pick(DRAFTS)
    if tag != WINNER_TAG:
        raise ValueError("expected the revenge draft to win, got " + tag)
    vet("polished-winner", POLISHED)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(POLISHED)
    print(POLISHED)


if __name__ == "__main__": main()
