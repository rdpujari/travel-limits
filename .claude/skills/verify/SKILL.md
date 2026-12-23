---
name: verify
description: Check the Travel Limits repository end to end - file hashes, headline numbers, replayed paths and unit tests. Use after any change, and before a commit or pull request.
---

# Verify

From the repository root, with Python 3.12, `numpy==2.2.6` and `pytest`. On Windows use the project's virtual environment.

```sh
python -I -B verify_release.py
python -I -B focus/check.py --paths
python -I -B focus/compare.py
python -m pytest -q -p no:cacheprovider auditor limit_guard
python -B verify.py
```

All five together take well under a minute. Done means every command exits with 0.

- `Mismatch: <file>` or `Failed <file>` means the file no longer matches its stored hash. If you meant to change the file,
  update the manifests as `CLAUDE.md` describes. If you did not, restore the file.
- `python -I -B check.py` (the earlier benchmark) is for Windows: it rewrites tables and compares bytes, so line endings
  make it fail on Linux and macOS.
- Changed the controller or a replay? Also run the replays in `docs/Reproduce.md`.

Report each command with its last line, and anything that did not run.
