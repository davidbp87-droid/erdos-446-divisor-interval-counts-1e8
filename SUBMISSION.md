# Submission — Erdős Problem #446 (finite exact result)

- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-25
- Publish consent: yes
- Repository: https://github.com/davidbp87-droid/erdos-446-divisor-interval-counts-1e8
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

## Claim

Finite partial result only — not a solution of #446 and no prize claim.

Exact counts m<=10^8 with >=1 and exactly 1 divisor in (n,2n) for n=10,100,1000,10000,100000; ratios in table.csv.

## How to check

    ./run.sh          # regenerate table + summary + verifier
    python3 verify.py # independent check + negative control

Novelty check 2026-12-25: OEIS A399690/A399691 (delta values) cited, not claimed. No December-2026 Zenodo/DataCite record or Erdős Problem a Day submission for #446 located. Strict "untouched" does not hold (Ford's theorem); only exact finite counts are claimed.
