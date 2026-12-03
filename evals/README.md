# Evals

The test cases (screenshots, expected findings and past reviews) are private and stay on the maintainer's machine. They are not in this repository.

What is here:
- `score_eval.py` scores one review against one case.
- `run_all.py` scores every case and is run by `tools/package.sh` before each build.

To run the tests, place a private `cases.json` with its `inputs/` and `outputs/` folders in this directory.
