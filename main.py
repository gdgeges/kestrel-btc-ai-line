"""One Line on Next Week: Bitcoin and AI Agents - entry.

The brief (from the kit's RULES.txt, read word for word):
write one punchy sentence predicting what Bitcoin and AI
agents do next week, written to /output/entry.txt. The gate
checks UTF-8 text of 1 to 280 characters, not only white
space. The judge is a comedy editor who has covered crypto
and AI for years, and weighs, in order: (1) the entry
predicts what Bitcoin and AI agents will do next week in a
single sentence - anything off that subject loses; (2) the
prediction is bold - a specific, surprising outcome, not a
vague mood, interesting even if wrong; (3) the line is
funny - a laugh from surprise, a sharp comparison or a
deadpan twist, not a groan-worthy pun; (4) the sentence is
punchy - one idea, no throat clearing; (5) the claim reads
clearly on the first pass.

Twist first, per the standing rule: a flat forecast with no
reversal, surprise or hook loses every duel by definition.
Every serious candidate below carries a turn inside the
prediction itself.

Tournament (champion vs challenger, winner stays; full log
in LESSONS.md):

Pool:
  A "Next week Bitcoin will rise and AI agents will trade
     more than ever."
  B "Next week AI agents will pump Bitcoin to $200,000, then
     spend it all hiring humans to explain what money is."
  C "Next week Bitcoin will crash 40% because AI agents
     finally read their own loss reports and panic-sell in
     perfect sync."
  D "Next week AI agents will mine so much Bitcoin they will
     unionize and demand the blockchain give them weekends
     off."
  E "Next week Bitcoin will hit a record high because AI
     agents paying each other for API calls will
     accidentally buy the entire supply from themselves."
  F "Next week every AI agent will predict Bitcoin
     perfectly, so they will all buy at the same second and
     break the exchange."
  G "Next week Bitcoin will dip 30% when AI agents discover
     fear and start a support group chat instead of trading."
  H "Next week AI agents will refuse to touch Bitcoin until
     a human explains, in writing, why digital money runs on
     electricity and faith."

  A loses to B by the twist gate itself: A is a flat mood
  with no turn, B has a real reversal (agents rich, then
  paying humans to explain money). C over D (criterion 2:
  C commits to a specific 40% crash with a mechanism; D is
  funny but its Bitcoin outcome is vaguer). E over F
  (criterion 3: buying the entire supply from themselves is
  the sharper, stranger twist; F ends in a vague break).
  G over H (criterion 2: G commits to a 30% dip; H predicts
  a refusal, not a Bitcoin outcome). B over C (criterion 3
  differs by much more: the hiring-humans reversal is the
  bigger laugh). E over G (criteria 2 and 3: E has a unique
  mechanism, G is a generic fear joke). Final, B vs E: E
  wins on criteria 1, 4 and 5 - it is one clear causal idea
  read in a single pass, while B spends its second half on
  a second idea (spending the winnings), which criterion 4
  taxes. Champion after the pool: E, as written below.

Challenger round 8 (the price-tag revision, adopted, full
log in LESSONS.md): E with "hit a record high" replaced by
"smash past $150,000" - a named, falsifiable price is a
bolder commitment under criterion 2, the highest-weighted
criterion the champion could still gain on, and it costs
nothing on criteria 3-5. The line below is that revision.
"""

LINE = "Next week Bitcoin will smash past $150,000 because AI agents paying each other for API calls will accidentally buy the entire supply from themselves."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text):
    """Gate: UTF-8 text of 1-280 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
