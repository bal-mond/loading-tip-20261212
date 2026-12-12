"""Funniest Loading Screen Tip for Real Life Wins.

Gate: /output/entry.txt, 1-160 chars, single sentence, at most 25 words,
a loading-screen tip about surviving everyday adult life.

Draft candidates, judged in order: (1) single sentence <=25 words on
subject, (2) laugh from a small familiar adult chore/indignity, not
generic tired/busy, (3) one clean turn that lands on first read,
(4) loading-screen voice: second person, short, fake helpfulness,
(5) quotable / re-readable.

 1. "Tip: If you sit down after cleaning one room, the other rooms
    will unionize and demand equal treatment."
    -> Funny image, but "unionize" needs a beat; turn is not instant.
 2. "Pro tip: Buy the nice trash bags now, because future you is
    already mad at present you."
    -> Real adult truth, but advice is sincere, not fake-helpful.
 3. "Tip: Always check for toilet paper before sitting down;
    adulthood has no respawn points."
    -> Strong game voice, but the toilet-paper gag is well-worn stock.
 4. "Remember: The laundry chair is not storage, it's a boss fight
    you keep postponing."
    -> Very quotable, laundry chair is universal; "boss fight" nails
       loading-screen voice. Slightly meme-adjacent, risk of stock.
 5. "Tip: Leave your keys in the same spot daily, unless you enjoy
    a free morning escape room."
    -> Clean turn, fake helpful, quotable. Keys gag is common though.
 6. "Pro tip: If you open the fridge and just stare, the leftovers
    gain confidence and multiply."
    -> Vivid, but the turn is fuzzy; why multiply?
 7. "Hint: Folding laundry immediately prevents it from becoming a
    textile-based roommate."
    -> "Textile-based roommate" is clever but wordy, lands slow.
 8. "Tip: Wash that one spoon now, before it invites forty friends
    to the sink."
    -> Tiny specific chore everyone knows, one clean escalation,
       fake-helpful imperative, re-readable. Strongest on 2+3+5.
 9. "Remember: You don't need a new sponge, you need to admit the
    old one has seen things."
    -> Good indignity, but two clauses muddy the single turn.
10. "Pro tip: If you say 'I'll remember that password,' you have
    just chosen hard mode."
    -> Great game voice, but password pain is tech-generic, not a
       small household chore.

Revision note: started with #4 (laundry chair) for its game voice,
then switched to #8: the lone spoon multiplying in the sink is a
smaller, more specific indignity, the escalation lands in one beat,
and it reads like a tip the game is smugly giving you. Trimmed to
14 words so it hits like a loading screen, not a sentence.
"""

import os

TEXT = "Tip: Wash that one spoon now, before it invites forty friends to the sink."

assert 1 <= len(TEXT) <= 160, len(TEXT)
assert "\n" not in TEXT
assert len(TEXT.split()) <= 25, len(TEXT.split())
assert TEXT.endswith(".") and TEXT.count(".") == 1, "must be a single sentence"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
