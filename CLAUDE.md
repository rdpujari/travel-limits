# Working on Travel Limits

Entry for ML for Microscopy Hackathon 3, challenge 3.25: when SEM autofocus controllers stop wrongly, measured on
offline replays of recorded grids. The research was frozen on 17 December 2026.

## Before you say you are done

Run the `verify` skill (`.claude/skills/verify/SKILL.md`) and report the last line of each command. If a check could not
run, say so.

## Do not

- Change a result file, a protocol or a preregistration. Failed and missed tests stay in the record.
- Write a number that no file in this repository supports. Name the file behind every number you add or change.
- Claim more than replays show. Nothing here ran on a live microscope.
- Change line endings. `.gitattributes` turns conversion off, and the manifests hash the exact bytes (many files are CRLF).
- Push to `main`: it also publishes the project page. Work on a branch. The owner decides on the merge.

## Editing a hashed file

Almost every file is listed in `release-sha256.json`, and files under `focus/` are also listed in `focus/manifest.json`.
After an edit, update the hashes in this order and change nothing else in the manifests:

1. the file's entry in `focus/manifest.json`, if it is under `focus/`
2. the entry for `focus/manifest.json` in `release-sha256.json`
3. the file's own entry in `release-sha256.json`

Do README and text edits in one go, then update the hashes once.

## Where things are

- `docs/Reproduce.md`: every command, from quick checks to full replays.
- `studies/README.md`: what was tested, including what failed.
- `focus/`: the frozen Agreement controller. `studies/Robustness 325/`: stopping rules and return results.
- `archive/`, `benchmark/`, `native/`: earlier work, kept as a record.
