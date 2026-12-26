# Erdős #446 — integers with a divisor in (n,2n): exact counts to 10^8

Finite partial result only. Erdős #446 asks the growth rate of delta(n), the density of integers divisible by some integer in (n,2n), and whether delta_1(n)=o(delta(n)); Ford (2008) determined delta(n) up to constants and disproved delta_1=o(delta). This package is not a solution
of the original problem and claims no prize.

## Result

Exact counts of m<=10^8 having at least one divisor in (n,2n), and exactly one such divisor, for n=10,100,1000,10000,100000 (`table.csv`): ratios at least one are 0.43526447, 0.38925189, 0.34874113, 0.32896587, 0.38451419; exactly-one ratios are 0.30055158, 0.24006786, 0.20321371, 0.17910683, 0.24204302. These are finite counts at X=10^8, not the densities delta(n) themselves (OEIS A399690/A399691 record delta values).

## Method

`solver.c` marks multiples of each d in (n,2n) with a saturating counter (cap 2) over m<=10^8. Computation run under `nice -n 10`.

## Verification (adversarial)

`verify.py` direct divisor enumeration per m for X=200000, n=10,100,1000 compared against solver at same X; ratio consistency checked on the full table. See `ADVERSARIAL.md`. Clean-copy `./run.sh` regenerates
the table, summary and verifier output.

## Novelty check (2026-12-25, dated search, not priority proof)

OEIS A399690/A399691 (delta values) cited, not claimed. No December-2026 Zenodo/DataCite record or Erdős Problem a Day submission for #446 located. Strict "untouched" does not hold (Ford's theorem); only exact finite counts are claimed.
