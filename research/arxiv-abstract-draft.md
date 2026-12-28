# arXiv Abstract — DRAFT (pre-submission, ready to verify)

**Target:** arXiv (cs.CR or econ.GN). arXiv abstracts should be ~1500 characters
max (the limit is generous but abstracts over ~1500 chars get truncated in some
views; keep under ~1900 to be safe).
**Current state:** revised 2026-12-29 for working paper v2.3.0 /
model-spec v2.1.3 (SCCR-A). Earlier drafts quoted the superseded v2.1.1
formula (~22% coverage, 171 blocks, ~99–100% below 1×) and must not be used.

---

## DRAFT A — arXiv abstract (primary, ~1500 chars)

> Bitcoin's fee market allocates scarce block space among competing
> transactions, but does it also internalize the long-term resource costs
> of permanently recorded blockchain data? We define the Storage Cost
> Coverage Ratio, annual-allocation form (SCCR-A) -- transaction fees per
> block over the annual allocated operating cost of the validating-node
> network per block -- and measure it on a frozen 155-block fee-history
> capture using a measured reachable-node census (26,586 nodes, a floor:
> non-listening nodes are unobservable). Average fees of $1,354/block
> against an allocated cost of $468/block give SCCR-A = 2.90, with 11% of
> blocks below the 1x calibration point: at the measured node floor, fees
> cover roughly 290% of annual allocated node cost. This is an upper
> bound, fragile to the unobservable true node population and to node
> cost (average coverage reaches 1x only above ~77,000 nodes or ~$2,679/yr
> per node at this fee level). We document two dimensional corrections,
> the second of which reversed our own earlier headline, reconcile
> average and marginal cost attributions, and reproduce the measurement
> in three independent implementations (JavaScript, Python, C). Whether
> the fee market internalizes long-lived resource costs at the true node
> population remains an open empirical question.

---

## DRAFT B — shorter (if the venue prefers a single-paragraph tight abstract, ~900 chars)

> We measure whether Bitcoin's fee market internalizes the recurring cost
> of replicated storage. The Storage Cost Coverage Ratio (SCCR-A) --
> block fees over annual allocated validating-node operating cost --
> averages 2.90 on a frozen 155-block capture at a measured reachable-node
> floor of 26,586 (11% of blocks below 1x), i.e. fees cover ~290% of
> annual allocated cost as an upper bound, fragile to the unobservable
> true node population. Two dimensional corrections are documented, the
> second reversing our earlier headline; the result is reproduced in
> three independent implementations (JS/Python/C). We claim a
> reproducible measurement with named break-evens, not a verdict.

---

## Notes
- **Upper-bound claims only** — never quote 2.90 without the measured-floor
  caveat and break-evens; the true population is unobservable.
- **Three-implementation claim is true** (cross_check.sh verifies
  JS=Python=C; avg SCCR-A 2.896450, max per-block diff 5e-7, 2026-12-27).
- **"First measurement" is the honest novelty claim** (arXiv:2103.05866
  already made the observation; we claim the measurement, not the idea).
- Sensitivity grid / Monte Carlo under v2.1.3 pending regeneration — no
  interval statistics in either draft until they land.
- External reproduction (D5) still pending; do not claim it.
- Final venue may impose its own limit; both drafts are safe.

## DONE vs LEFT
- **DONE (verified, in working tree — not shipped):** both drafts rewritten
  to SCCR-A v2.1.3 numbers matching working paper v2.3.0.
- **LEFT / TODO:** Prateek picks A or B (or edits); sync into arXiv
  submission field; external reproduction (D5) before submission.

*Bitcoin Sahi Research — arXiv abstract drafts for the SCCR-A paper
(revised 2026-12-29).*
