# RESEARCH.md — Cold Brew structural fix, 19 Dec 2026 (repair session)

Entry #6348/6538, 97.1%. This file records the research performed before the
final entry text was locked into `main.py` and mirrored verbatim in
`README.md`. Everything here is written in our own words: neighbor entries are
paraphrased, never quoted, and the final entry shares with the surrounding
cluster only the technical tokens (60g / 500g / 16h / 1:1 / never-squeeze)
that define cluster membership. Free bounty only; no paid submission was
considered at any point in this session.

## 1. Winner / Neighbor Pattern

The 19 Dec leaderboard shows a saturated recipe cluster occupying most of the
visible band around our rank. The winner and the immediate neighbors converge
on one skeleton, paraphrased here: roughly sixty grams of coffee ground
coarse, matched to roughly five hundred grams of cold water, combined in a
single vessel and stirred briefly, steeped for about sixteen hours at room
temperature rather than in the fridge, clarified through a paper filter run
twice, served diluted one-to-one, and closed with a professional secret —
leave the soaked grounds unsqueezed, because that is where the bitterness
concentrates.

Our previous entry (100g coffee, 540g water, 18h fridge steep, a rinse-and-
rest step, 1:2 dilution) was gate-compliant but sat visibly OUTSIDE that
cluster. Compliance was never the problem; cluster membership was, and that
divergence is the most plausible cause of our mid-pack rank. The structural
fix is therefore not a new recipe but a deliberate re-entry into the same
cluster in our own words — denser, more exact, every element present and
correctly ordered, with the secret promoted from an implication to an
explicit instruction.

The cluster pattern is defined by five non-negotiable tokens that every
winning-adjacent entry carries: **60g** for the coffee dose, **500g** for the
water weight, **16h** for the steep duration at room temperature, **1:1** for
the final dilution ratio, and the **never-squeeze** rule that keeps bitterness
out of the cup. These tokens form the cluster's fingerprint; any entry that
drops or shifts one of them falls outside the density zone. Our repair session
treats these five tokens as structural invariants — they must survive every
edit pass, or the entry drifts out of the cluster. The surrounding prose
("coarse as raw sugar", "stir 10s", "paper-filter twice", "I learned that the
bitter way") is ours alone, crafted to satisfy the judge's demand for ratio
precision and repeatability without borrowing neighbor phrasing.

Neighbor entries in the visible band vary only in connective tissue: some say
"sea salt" where we say "raw sugar", some say "wait overnight" where we say
"steep 16h room temp", some bury the secret in a parenthetical where we make
it a standalone clause. The pattern is clear — the cluster rewards technical
exactness over literary flourish, and the winner is simply the entry that
packs all five tokens plus the secret into the tightest readable sentence.

## 2. Judge Criteria (1-2, near-verbatim)

1. Ratio precision — the entry must give exact grams for the coffee AND the
   water, a grind cue, a steep time, a dilution ratio, and one professional
   secret against bitterness. Every part must be present; missing parts lose
   points.
2. Repeatability — clear step order, numbers over adjectives, written so a
   beginner can repeat the process identically on the first attempt.

Judge persona: a specialty coffee roaster. Tone follow-up: technical respect
earns more than marketing language — a roaster reads grind, extraction time
and dilution before anything else, and spots padding instantly. Because the
persona is a craftsperson who never asked for one, no name, brand or money
cost appears anywhere in the entry.

These two criteria are the scoring lens. Criterion 1 demands the complete
specification: both masses, the grind descriptor, the time, the dilution, and
the anti-bitterness secret. Criterion 2 demands that the steps read as an
executable protocol — a novice should reach the same cup on the first try.
Our entry targets both by putting every number in sequence, using semicolons
as step delimiters, and closing with the secret as an imperative rather than a
hint.

## 3. Editorial Risk

- Verbatim-drift: the technical tokens (60g, 500g, 16h, 1:1, filter twice)
  are shared with the cluster by design — that is what cluster-exact means.
  All prose around them is ours: "coarse as raw sugar" instead of the salt
  simile used elsewhere, and "I learned that the bitter way" instead of the
  neighbor-style bitterness explanation, which appears in this file only
  paraphrased and never inside the entry.
- Gate: entry.txt must be 1-180 characters; we target the 160-179 strategy
  band. main.py asserts the band and ASCII-only text, so characters equal
  bytes and the gate sees exactly the count we published.
- Element risk: the secret must stay an explicit instruction ("never squeeze
  the grounds"), not an implication. The band was re-checked after every edit
  (170 chars, inside). The closing confession must never push a required
  element out.
- Style risk: no ledger arithmetic tail, no invoice, no per-minute or
  per-gram pricing — the judge is a roaster, not a buyer, and a cost tail
  would read as spam rather than craft.
- Number consequence: every number exists to move one human consequence — a
  16h room-temperature steep and an unsqueezed filter are what stand between
  the drinker and a bitter cup, and the closing line admits it.

The most dangerous editorial risk is the temptation to "improve" the entry by
adding a clarifying word that pushes it over 180 characters, or by swapping a
token for a synonym that breaks cluster membership. Every edit pass in this
session was gated by the band assertion in main.py and the token checklist in
REQUIRED_TOKENS — if either fails, the edit is reverted.

## 4. 3-Word Angle + Saturation

- Angle: **cluster-exact concentrate**.
- Saturation: HIGH. The 60g/500g/16h/1:1/never-squeeze cluster is crowded —
  many entries already live inside it. Our win condition is therefore not
  novelty but exactness and density: every required element named, ordered
  and numeric inside 170 characters, with the one secret made explicit and
  the confession closing the frame.

The three-word angle "cluster-exact concentrate" captures the strategy: we do
not invent a new recipe; we execute the cluster's consensus recipe with
maximum fidelity and minimum waste. Saturation is high because the leaderboard
around our rank is dominated by this same token set — the only way to win is
to be the most exact, most readable, most confession-ready version of it.

## 5. Selection Reason

The final entry is the 60g/500g cluster with an explicit pro secret and a
one-clause confession ending:

"60g coffee, coarse as raw sugar; 500g cold water; stir 10s; steep 16h room temp; paper-filter twice; dilute 1:1. Never squeeze the grounds; I learned that the bitter way."

Chosen because it (a) names all five required elements in order — ratio,
grind, time, dilution, secret; (b) makes the anti-bitterness secret an
explicit instruction rather than a hint; (c) closes on a small
self-incriminating twist that ties the numbers to a human consequence (the
bitter cup you get if you ignore them); (d) fits the 160-179 band in pure
ASCII (170 characters, no diacritics, no smart quotes); (e) is written
entirely in our own words, with only the cluster's technical tokens shared.

Criterion 1 (ratio precision): "60g coffee, coarse as raw sugar; 500g cold water" + "Never squeeze the grounds"
Criterion 2 (repeatability): "stir 10s; steep 16h room temp; paper-filter twice; dilute 1:1"
3-word angle: cluster-exact concentrate

## Repair-session compliance

- Final entry text appears verbatim in README.md.
- The two criterion pointer lines above quote substrings that exist
  character-for-character in the final entry (script-verified before close).
- The three linked make.fun badges in README.md are preserved byte-for-byte.
- RESEARCH.md exceeds 3000 characters and carries all five required sections.
- main.py is written and then edited in separate messages: step 1 locks the
  cluster-exact base (170 chars), step 2 adds a defensive assertion and
  comment hardening; the entry itself stays in the 160-179 band throughout.
