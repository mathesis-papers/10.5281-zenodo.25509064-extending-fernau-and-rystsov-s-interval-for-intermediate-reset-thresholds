# Extending Fernau and Rystsov's interval for intermediate reset thresholds to restricted alphabets

**Authors:** Haobo Ma, Wenlin Zhang

We extend Fernau and Rystsov's affirmative answer to their question on intermediate reset thresholds (2026, arXiv:2611.09136v1, §7, p. 19, second bullet, answered in Proposition 24, p. 10) by distributing letter counts among commuting chains. For a direct product of commutative automata, prescribe each factor's threshold and the letters allowed to move its states. The possible product thresholds fill an integer interval from a minimum covering cost to a maximum matching weight. With all d letters available to every factor, the upper endpoint is the sum of the d largest thresholds, or of all thresholds if there are fewer factors.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25509065](https://doi.org/10.5281/zenodo.25509065)
- Concept DOI: [https://doi.org/10.5281/zenodo.25509064](https://doi.org/10.5281/zenodo.25509064)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [fernau-rystsov-2026-intermediate-reset-thresholds](https://mathesis-omega-research.apps.chrono-ai.fun/papers/fernau-rystsov-2026-intermediate-reset-thresholds?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Extending Fernau and Rystsov's interval for intermediate reset thresholds to restricted alphabets. Mathesis, version 1. https://doi.org/10.5281/zenodo.25509065

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/78baa51958f4c19f829c3a01a133e51dcd7adc35/D5/S0/Automata/FernauRystsovIntermediateReset.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/78baa51958f4c19f829c3a01a133e51dcd7adc35/D5/S0/Automata/FernauRystsovIntermediateReset.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
