# CI evidence receipt / Reçu de vérification CI

A red job is not, by itself, evidence that an assertion failed. This standalone,
standard-library-only example compares an expected commit and environment with
a normalized CI record. No repository access, authentication or network is needed.

```sh
python3 -m lab.ci_receipt research/examples/ci-receipt.json
python3 -m unittest discover -s tests -p test_ci_receipt.py -v
```

The supplied example is entirely synthetic and returns UNKNOWN for execution
and NO_VERDICT for tests. It deliberately does not identify a cause.

- **Identity:** exact object ID matches, differs, or is missing.
- **Environment:** recorded values match, differ, or are incomplete. Only
  baseline key names are listed in the output; their values are not echoed.
- **Execution:** explicit not-started or skipped job, unknown, empty test
  record, or a record containing test counts.
- **Verdict:** no evidence, incomplete coverage, test failure, or test pass.
  Counts represent distinct test outcomes from the same recorded attempt.
  An omitted or entirely empty run never qualifies.

The input uses schema ci-receipt-input/1: expected.commit, expected.environment,
run.commit, run.job, run.environment, and run.tests. A completed test record
contains complete, passed, failed, skipped, expected_failures and
unexpected_successes. Use null for evidence you do not have. Do not map a
generic job failure to failed tests; that field must come from a test report.

Qualification requires matching identity and environment, a successful job,
a complete report and only passing tests. The optional --require-qualified
makes an unqualified receipt exit 1; invalid input exits 2. By default a valid
classification exits 0, regardless of whether the job qualifies.

This tool does not attest that the input is genuine, parse raw GitHub logs,
infer the cause of a failure, execute tests or repair CI. Supply normalized
metadata from a trusted exporter and preserve the original receipt separately.
Do not put credentials or private logs in a public fixture.

## Five-minute trial for a first-time reader

From a checkout of the public repository, run the first command above with
Python 3. No token is needed. Can you explain why the example is a valid report
but has no test verdict? Note the first step or wording that made you hesitate.
In the second command, look for the tests that separate missing evidence from
an observed test failure. The example is not a GitHub run.

## Public reference workflow pilot

The Python unittest step records its observed counts and the checked-out commit.
A later step compares these with the workflow's expected commit and its
Linux/Python 3 baseline. Find `reference-unittest-receipt` in the run's
artifacts. The receipt covers only that unittest step, not the workflow or
the browser and research checks. The baseline does not pin every dependency
or attest the origin of input. No receipt (for example, if GitHub never
starts a runner) is not proof of either a test pass or a test failure.

Research direction and ownership attribution: Michael Chaloux Stark.
Implementation assistance: ChatGPT / OpenAI. The files of this example only
and its two Python pilot files are covered by [the scoped MIT notice](CI-RECEIPT-LICENSE.txt).
