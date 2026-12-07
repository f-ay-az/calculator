# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: a9fd480fc259b7567138a02adf03784fcf1f5015
- Reused lab files, tests and examples: calculator.py, check.sh, Dockerfile, test_calculator.py, run.sh, requirements-dev.txt
- Feature branch and PR: [NAME: coursework, URL: https://github.com/f-ay-az/calculator/pull/8 and saved PR file in evidence/pull_request.png]
- Self-review: Added a multiplication test and had a working result, ran the original pytests verifying the calculator worked, created coursework branch to separate work from main and recorded the starting commit hash so we can trace back to the right time.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1, R5 - test_batch_calculator.py, test_multiply()
- Expected result and actual failure: Input: "multiply", "10", "9", Expected return: "OK", "90", "" Actual failure: NotImplementedError
- Before/fix commits:
- Before: 94bb2dc74589da2d96789313eba4d528ddeeaa35
- Fix: 1c4ca53b0e720ec9024ba8462242f890630f929b
- Failing/passing local runs:
- Command: python3 -m pytest -v > evidence/local-before.txt 2>&1
- Outcomes: 1 failed, 6 passed
- Saved log path: evidence/local-before.txt
- Failing CI runs: URL: https://github.com/f-ay-az/calculator/actions/runs/47713610056, matching commit hashes: 94bb2dc74589da2d96789313eba4d528ddeeaa35 and saved files in evidence/ci-before.png and ci-before.txt
- Passing CI runs: URL: https://github.com/f-ay-az/calculator/actions/runs/47720034166/job/146305310937, matching commit hashes: 1c4ca53b0e720ec9024ba8462242f890630f929b and saved files in evidence/ci-after.png and ci-after.txt
- CI diagnosis: Event: push, runner: ubuntu-latest, job: tests, failed step: 5, and useful log message: raise NotImplementedError("Complete process_calculation for the coursework")
E       NotImplementedError: Complete process_calculation for the coursework
batch_calculator.py:21: NotImplementedError
FAILED test_batch_calculator.py::test_multiply - NotImplementedError: Complete process_calculation for the coursework
- Cause and implementation fix: process_calculation() method was unfinished and didn't have error handling implemented. Raised NotImplementedError whenever it was called, which is why test_multiply() failed instead of receiving "90" the expected result.

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
