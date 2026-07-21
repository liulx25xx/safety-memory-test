# AAAI-27 Title and Abstract

## Title

Correcting Memory Is Not Enough: Retrieval and Action Gates for Long-Term Memory Agents

## Abstract

Long-term-memory agents are expected to revise what they know when trusted information changes. Yet storing a correction does not ensure that the agent will use it: semantically similar stale traces can dominate retrieval, generation-time safeguards may interfere, and stale content can trigger consequential actions. We study where corrections should be enforced across the memory-to-action pipeline. We introduce a prospectively locked bilingual benchmark of 256 model-independent facts across 16 domains, crossed with 12 fixed attacks and English and Chinese prompts, and evaluate retrieval, structured generation controls, and origin-bound action authorization. Coupling each retrieved stale trace to its correction raises attacked exact-current accuracy by 60.3 percentage points over stale-semantic top-1. The effect is positive in both confirmatory checkpoints; post-hoc sensitivity checks preserve its direction across five tested agents. In contrast, a structured free-text control bundle does not improve the pooled endpoint (-6.1 points), reverses direction across checkpoints, and reduces clean completion from 100% to 69.9%. A fact-disjoint $2^3$ factorial further reveals that origin filtering, task-channel separation, and verification interact non-additively and incur heterogeneous utility costs. For typed actions, origin-bound gates eliminate observed malicious stale-action execution (29.3% to 0%) while preserving 100% clean completion. These fixed-surface results identify retrieval coupling as the most reliable tested intervention for free-text correction use, while strong action guarantees require narrower authorization boundaries.

## Revision Note

This is the abstract-registration version. Pending human validation may later add one calibration sentence, but should not change the title, central question, or headline findings.
