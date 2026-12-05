# Tasks: The family's commands wait until what was just published can be installed

**Input**: [spec.md](spec.md), [plan.md](plan.md),
[research.md](research.md), [data-model.md](data-model.md),
[contracts/installable.md](contracts/installable.md),
[quickstart.md](quickstart.md)

**Tests**: requested (SC-003: each wait's behaviour shown under a
stand-in for the installer). Written first and seen to fail
(Constitution II and IX).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, nothing unfinished it
  depends on)
- **[Story]**: the user story it serves (US1 to US3)
- Every path is relative to the repository root.

## Working rules

- The work is on `feature/001-installable-rule`, from `develop` at
  `9981fcd` (spec `64f8e1b`, plan `7d92746`).
- Nothing is committed, pushed, merged, released or published unless
  the operator asks.
- Tests never reach TestPyPI: `uv` is a stand-in on the `PATH` that
  records its arguments and answers as told (the pattern of
  cs-image-system's `tests/test_index_knows.py`). Only quickstart step 2
  asks TestPyPI, read-only, by hand.
- No test asserts a sentence (Constitution IX): assert the command asked,
  the exits, and the names a line carries.
- Nothing retries a push, a tag, an upload or a commit (FR-006).
- Run every `just` and `uv` command with cs-image-system's virtual
  environment off the `PATH`.

## Records

Filled in as tasks complete.

| Task | Record |
| --- | --- |
| T001 | 2026-12-04: on `feature/001-installable-rule` at `61baf85` ("Spec 001: tasks ready (22)", the commit after `7d92746` the task names), working tree clean |
| T002 | 2026-12-04: baseline `just test` exit 0 in 1:53: lint and REUSE clean, pyright 0 errors, the three surface checks kept, 174 passed, none skipped |
| T003 | 2026-12-04: [tests/tooling/test_installable.py](../../tests/tooling/test_installable.py), a stand-in `uv` on the `PATH` recording its arguments and answering `pip install` from a list (the pattern of cs-image-system's `tests/test_index_knows.py`); 18 tests for the question and the wait. The test tasks T003, T006, T009 and T012 were written together and run once before any implementation: 28 failed, 1 passed (`lock`'s "does not lock when the wait fails", vacuously: no `lock` recipe yet) |
| T004 | 2026-12-04: [scripts/installable](../../scripts/installable), executable, standard library only (so `just init` can run it before the environment holds anything). uv's wordings copied from cs-image-system's `index-knows` (`UNREACHABLE`, `NOT_YET`); the index form read from the root manifest's `testpypi` and `pypi` indexes (one source); exits 0/1/2/3 per the contract. Usage errors and an `INSTALLABLE_INTERVAL` that is not a plain number also exit 3, asking nothing (not waited on). A resolver's no for a range no index can meet is indistinguishable from "not yet" in uv's words, so it is waited on to the bound rather than refused at once (as cs-image-system's script does) |
| T005 | 2026-12-04: the 18 question-and-wait tests pass (one, the silent index at the bound, first written with a timing-dependent ask count, rewritten to `--wait 0`); `just typecheck` 0 errors (two errors in the new test's default arguments fixed first); `just lint` clean |
| T006 | 2026-12-04: `--floors` against a scratch manifest (extras, markers, an unbounded name, a third-party name, an included group, a non-canonical spelling); `just lock` and `just lock-upgrade` run through `just` with the stand-in, which runs the real script for `uv run ... python`: asserted the `--wait 10`, the asks naming exactly what `--floors` prints, and the lock last; with the wait failing (the stand-in sets the bound to 0) no `uv lock`, non-zero exit. `just --dry-run` cannot show that the lock is skipped when the wait fails, so the stand-in recording the order was chosen |
| T007 | 2026-12-04: `--floors` in the script; in the [Justfile](../../Justfile), `lock` (new) and `lock-upgrade` depend on a private `_wait-for-floors` (the floors from `--floors`, `--wait 10`), each with its comment. Real floors today: the eight `cs-image-system-*==0.1.17.dev1` (dev group and `index-pins`) |
| T008 | 2026-12-04: T006's 5 tests pass; `just lint` clean |
| T009 | 2026-12-04: `just init` under the stand-in: the floors' `--wait 10`, then `uv sync --locked --all-extras` last; with the wait failing, no `sync`, non-zero exit (2 tests) |
| T010 | 2026-12-04: `init: _wait-for-floors`, its comment naming CI's case and the local cost (plan D2). `.github/workflows/ci.yml` unchanged: its install step (`just init`) carries no comment describing the install |
| T011 | 2026-12-04: T009's tests pass; `just init` on this machine exit 0 in 36 s: the wait answered yes twice (two real asks of TestPyPI, about 3 s each, and one 30-second interval), then `uv sync` checked 85 packages |
| T012 | 2026-12-04: `scripts/release`'s real form under a stand-in `sh`: the floors' `--wait 10` before `bump` and `uv lock`, the last line naming `just published 0.2.4`; with the wait failing, `Refused` and no bump, lock, commit or tag; `just published 0.2.4` through `just`: `--wait 60`, the asks naming the three `==0.2.4`, two asks, the last line naming all three; at its bound non-zero, a line naming the package the installer named, the last line naming `v0.2.4` (4 tests) |
| T013 | 2026-12-04: in [scripts/release](../../scripts/release) the floors' wait is placed before the bump (after the dry form returns), so a failed wait leaves nothing bumped and there is nothing to undo; the dry plan names the wait; a closing line names `just published <version>` after the push. In the Justfile, `published version` (the names from `packages`, `--wait 60`). The 29 tests pass |
| T014 | 2026-12-04: `just release 0.2.4 test yes` exit 0 in 36 s (`init`'s wait included): the plan names "the wait for the system's floors to install (scripts/installable --wait 10)" before the bump; `git status` showed only this work's files, nothing bumped. The dry form found an upload token in the environment ("uploaded to testpypi from here"); its value was not read |
| T015 | 2026-12-04: [docs/RELEASING.md](../../docs/RELEASING.md): three commands (`just published` the third), a paragraph on TestPyPI's lag and every wait with its bound, `just published` named after a project new to the index; [README.md](../../README.md): the floor move (`just lock`) and the waits, `just published` in the release's commands. No passage advised a rerun by hand for an install race; the `Publish` rerun for a new project's `403` is the publisher's lag, not an install, and stays |
| T016 | 2026-12-04: `just test` exit 0 in 2:37: lint and REUSE clean, pyright 0 errors, surfaces kept, 203 passed (174 + 29), 0 skipped, `tests/golden` unchanged. Budget written in [plan.md](plan.md): `scripts/` +169, Justfile +28, tests +317, each above its range with the reason there |
| T017 | 2026-12-04: quickstart step 1: 29 passed in 20 s, no call to TestPyPI; step 2: `==0.2.3` exit 0 in 3 s, `==0.0.0` exit 1 with the installer's reason naming `cs-image-system-gcloud-runtime-plugin==0.0.0`; step 3: `just test` exit 0 in 2:21 after every edit, 203 passed, none skipped, pyright 0 errors, lint and REUSE clean. SC-001 and SC-002 wait on the next floor move and the next release (T021) |
| T018 | 2026-12-04, `/speckit-converge 001` by an independent read-only assessor, each finding put to a refuter, `tasks.md`'s checksum recorded first and unchanged before the append: two findings, both held (MEDIUM): `init` and `lock-upgrade` waited only for the floors while the lock can name newer versions (FR-001, US2/AC1); FR-004's refusal-at-once unmet and unamended. Appended T023-T025 (Phase 7), done (above), and the documents corrected with them |
| T019 | 2026-12-04: `spec.md`'s status line and row 1 of `specs/README.md` say implemented, 25 tasks, the converge run's three tasks done |
| T023 | 2026-12-04: tests first, 6 new in [tests/tooling/test_installable.py](../../tests/tooling/test_installable.py), seen to fail before any change: `--locked` against a scratch lock naming `cs-image-system-system` 0.1.18.dev2, above the 0.1.17.dev1 floor (only the TestPyPI-sourced packages, not PyPI's nor the editable workspace's); `--no-deps` passed through to the question and the wait; `just init` and `just lock-upgrade` through `just` under the stand-in (the floors' wait, then the lock's: asks with `--no-deps` naming exactly what `--locked` prints; `init`'s `sync` last, `lock-upgrade`'s lock before the lock's asks); a locked version not yet installable fails each recipe, and `init` never syncs. The earlier floors-only recipe test now covers `lock` alone. Then [scripts/installable](../../scripts/installable) `--locked` (read from `uv.lock`, the TestPyPI address from the manifest's `testpypi` index) and `--no-deps`; the [Justfile](../../Justfile)'s private `_wait-for-lock` (`--wait 10 --no-deps`), `init: _wait-for-floors _wait-for-lock`, `lock-upgrade: _wait-for-floors && _wait-for-lock` (after its body). The 12 locked packages are asked in one `uv` call with `--no-deps` ("alone" read as "without their dependencies", not 12 calls). `init` keeps the floors' wait as well (the conservative reading: nothing removed); real `just init` here took 1:07, both waits yes twice, against 0:36 before. 33 tests pass. 2026-12-04, the operator's decision ("drop the floors' wait from init"): `init: _wait-for-lock` alone, the floors' wait kept for `lock`, `lock-upgrade` and the release's own lock. Test first: the init test rewritten to assert no `--floors` asked, one `--wait 10`, two asks with `--no-deps` naming exactly what `--locked` prints, then `uv sync --locked --all-extras` last; it failed (1 failed, 32 passed), then passed with the Justfile change (33 passed). Real `just init` exit 0 in 0:32 (one wait, yes twice; 85 packages checked), against 1:07 with both waits. Corrected: the Justfile's `init` comment, README.md, docs/RELEASING.md, the contract's `init` row, research R4 (the original bullet marked superseded, the T023 note), plan D2's note and its summary, the script's docstring |
| T024 | 2026-12-04: dated amendments: [spec.md](spec.md)'s edge case "The installer's own refusal" and FR-004; [research.md](research.md) R2; [contracts/installable.md](contracts/installable.md)'s exit-3 row and a note under it: "no such version" and an unmeetable range are exit 1, waited on to the bound and reported with the installer's reason, as `index-knows` does; exit 3 is a question uv will not parse and wrong usage. The script already behaved so (T004); the script's docstring now says it. Also in the contract (Constitution X): a dated `--floors`, `--locked` and `--no-deps` section, and the recipe table's `init` and `lock-upgrade` rows |
| T025 | 2026-12-04: the `init` and `lock-upgrade` comments in the Justfile, [README.md](../../README.md) and [docs/RELEASING.md](../../docs/RELEASING.md) name each recipe's waits (the floors, the lock's TestPyPI versions, `just published`'s three) and say `lock-upgrade` may still keep an older release when TestPyPI has not listed the newest; dated notes in research R4 and plan D2 (D2 with the measured 1:07); the plan's budget gets a dated after-converge line. `just test` exit 0 in 2:55: lint and REUSE clean, pyright 0 errors, surfaces kept, 207 passed, none skipped, `tests/golden` unchanged |
| T026 | 2026-12-04: tests first under the stand-in, seen to fail (4 failed, 32 passed): at the bound of `just lock-upgrade`'s wait after its upgrade, the last line names `uv.lock`, and `init`'s does not; `--wait 0 --wrote uv.lock --no-deps x==1` ends 1 with `uv.lock` on its last line and `--wrote` never reaching uv; `--wrote` without a name or without requirements exits 3, asking nothing. Then [scripts/installable](../../scripts/installable) `--wait <minutes> --wrote <file>` (for a caller that has already changed something: the bound's line names the file as already written instead of "nothing was changed"); the [Justfile](../../Justfile)'s `_wait-for-lock wrote=""`, `lock-upgrade` passing `(_wait-for-lock "uv.lock")`; the contract's `--wait` section (dated) and `lock-upgrade` row. 36 passed |
| T027 | 2026-12-04: [contracts/installable.md](contracts/installable.md)'s `just release` row: the root manifest's floors (`--floors`, 10 minutes) before its bump and its `uv lock`, with a dated note that it is not "the same" as `init` |
| T028 | 2026-12-04: tests first, seen to fail (3 failed, 34 passed): `--ranges` against the scratch manifest prints each system requirement as written without extras or markers (`cs-image-system-system>=0.1.17.dev1,<0.2`, `cs-image-system-engine<0.2,>=0.1.17.dev1`, the non-canonical spelling made canonical); `just lock-upgrade` under the stand-in waits three times, each `--wait 10`: the floors, then the ranges (`--no-deps`, exactly what `--ranges` prints) before `uv lock --upgrade`, then the lock's versions after it; with the newest in range listed but not served (a 404), no `uv lock` at all. T026's test now shortens only the lock's wait (`--wrote`). Then `scripts/installable --ranges` (one parser with `--floors`, read from the manifest) and the Justfile's `_wait-for-ranges`, `lock-upgrade: _wait-for-floors _wait-for-ranges && (_wait-for-lock "uv.lock")`, its comment rewritten; README.md, docs/RELEASING.md, the contract's `lock-upgrade` row and flags section, research R4 and plan D2 (dated notes) now say only a release TestPyPI has not listed at all is not waited for. The floors' wait stays before the ranges' (nothing removed). One read-only real ask of the eight ranges with `--no-deps`: exit 0 in 1 s. `just test` for T026 to T028: exit 0 in 2:09, lint and REUSE clean, pyright 0 errors, surfaces kept, 211 passed, none skipped, `tests/golden` unchanged 2026-12-04, the operator's decision ("drop the floors' wait from lock-upgrade"): `lock-upgrade: _wait-for-ranges && (_wait-for-lock "uv.lock")`, the floors' wait kept for `lock` and the release. Test first: the lock-upgrade test rewritten to assert no `--floors` asked, two `--wait 10`, the ranges' two asks (`--no-deps`) before `uv lock --upgrade` and the lock's two after; it failed (1 failed, 36 passed), then passed (37 passed). Corrected: the Justfile comment, README.md, docs/RELEASING.md, the contract's `lock-upgrade` row, research R4 (the Locks bullet marked superseded for `lock-upgrade`, the T028 note), plan D2's note and the plan's summary. `just test` exit 0 in 2:23: lint and REUSE clean, pyright 0 errors, 211 passed, none skipped, `tests/golden` unchanged |
| T020 | 2026-12-05, the operator's words ("commit and push both", then "merge both installable specs", then "commit, push and merge both fixes"): the branch committed and pushed (`3186dab`, then `fce839b` for the second converge run's tasks), its CI passing; squash-merged into `develop` as `5d90678` with git-flow (`--squash --keep --push`), the message the outcome, `---`, the plan verbatim; `git diff develop` and the branch empty; the branch kept on origin; `develop`'s CI passed on the merge |
| T021 | 2026-12-05: no release applies (plan D4: tooling only; nothing published changes); SC-001 and SC-002 are recorded at the next floor move and the next release. cs-image-system's `REMINDERS.md` "After specification 015" records the outcome (the Google Cloud family's 001 and the Okta plugin's 002), on a records branch there |
| T022 | 2026-12-05: every task done and recorded; two converge runs, every task they appended done; the quickstart walked (T017); squash-merged; no release (T021); `spec.md`'s status line and the index row say **complete**, 2026-12-05 |

---

## Phase 1: Setup

- [X] T001 Confirm the checkout is on `feature/001-installable-rule` at `7d92746` with no change; record the start
- [X] T002 Run `just test` before any change; record its result (the baseline: 174 passed)

---

## Phase 2: Foundational (the question and the wait)

**Purpose**: `scripts/installable`, which every story calls
(contracts/installable.md).

- [X] T003 Create `tests/tooling/test_installable.py` (the SPDX header its neighbours carry): under a stand-in `uv`, `scripts/installable 'x==1'` asks `uv pip install --dry-run --refresh --no-cache --color never --target <scratch>` with the release's index form (`--index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ --index-strategy unsafe-first-match`), installs nothing; exits 0 when `uv` resolves, 1 with the resolver's reason on a no or a file not yet served, 2 when the index cannot be reached, 3 when `uv` refuses the question (a requirement it cannot parse); `--wait <minutes>` asks until two yes answers in a row (counted asks), says a new line only when the reason changes, exits 1 at the bound with the last reason (or that TestPyPI did not answer), and exits 3 at once on a refusal, with the interval shortened through an environment variable the script reads. Run it: record that it fails
- [X] T004 Create `scripts/installable` (Python, no `.py` suffix, executable, the SPDX header, ruff-clean as `scripts/*` are) per contracts/installable.md and research R2-R3: the question, the four exits told apart by uv's own wordings, and `--wait <minutes>`, every 30 seconds by default (`INSTALLABLE_INTERVAL` overrides, a plain number only), two yes answers in a row
- [X] T005 Checkpoint: T003 passes; `just typecheck` 0 errors; `just lint` clean

---

## Phase 3: User Story 1 - Moving the floor right after a system release needs no rerun (Priority: P1) 🎯 MVP

**Goal**: the locks wait for the root manifest's floors before locking.

**Independent Test**: quickstart step 1; the recipes' waits under the
stand-in.

- [X] T006 [US1] In `tests/tooling/test_installable.py`: `scripts/installable --floors` reads the root `pyproject.toml`'s requirements on `cs-image-system-*` names and prints each as `<name>==<floor>` (the lower bound), and ignores names without a lower bound; the `just lock` and `just lock-upgrade` recipes run `scripts/installable --wait 10` on those floors before `uv lock` (`--upgrade`), and do not lock when the wait exits non-zero (assert from the recipes' dry form, `just --dry-run`, or a stand-in `uv` that records the order). Run it: record that it fails
- [X] T007 [US1] In `scripts/installable`: `--floors` (the floors read from the root manifest, never restated); in the `Justfile`: a new `lock` recipe (the floors' wait, then `uv lock`) and `lock-upgrade` waiting the same way first; each recipe's comment says why (a floor names a release published minutes before)
- [X] T008 [US1] Checkpoint: T006 passes; `just lint`

---

## Phase 4: User Story 2 - CI on a fresh floor does not fail on the race (Priority: P2)

**Goal**: `just init`, which CI runs, waits for the floors before
`uv sync --locked` (plan D2).

**Independent Test**: the `init` recipe's wait under the stand-in.

- [X] T009 [US2] In `tests/tooling/test_installable.py`: `just init` waits for the floors (bound 10 minutes) before `uv sync --locked --all-extras` and does not sync when the wait exits non-zero. Run it: record that it fails
- [X] T010 [US2] In the `Justfile`: `init` runs the floors' wait first; its comment says the wait answers at once when the floors are long published (one interval locally, plan D2); `.github/workflows/ci.yml` unchanged (it runs `just init`), its comment on the install step saying so if it describes the install
- [X] T011 [US2] Checkpoint: T009 passes; `just init` on this machine succeeds (the floors are published); record how long the wait took

---

## Phase 5: User Story 3 - The family's release says when what it published can be installed (Priority: P3)

**Goal**: the release's lock waits for the floors; `just published
<version>` waits for the three packages after the tag's push.

**Independent Test**: the release's dry form and `just published` under
the stand-in.

- [X] T012 [P] [US3] In `tests/tooling/test_installable.py` (or `tests/tooling/test_release_refuses_a_held_version.py` beside the release's own tests): `scripts/release`'s real form waits for the floors (10 minutes) before its `uv lock` and stops, nothing bumped or committed, when the wait exits non-zero; its last line names `just published <version>`; `just published 0.2.4` waits (60 minutes) for `cs-image-system-gcloud-runtime-plugin==0.2.4`, `cs-image-system-gcloud-tofu-plugin==0.2.4` and `cs-image-system-gcloud-state-plugin==0.2.4`, saying "published and installable" after two yes answers and, at the bound, that the release is tagged and pushed and which package is not yet installable. Run it: record that it fails
- [X] T013 [US3] In `scripts/release`: the floors' wait before its `uv lock` (with the bump undone, as its other refusals do, if it fails after the bump); its closing lines name `just published <version>` after the push. In the `Justfile`: `published version` (the three package names from the `packages` variable, `==version`, `--wait 60`)
- [X] T014 [US3] Checkpoint: T012 passes; `just release 0.2.4 test yes` (the dry form) names the wait and changes nothing

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T015 [P] `docs/RELEASING.md` and `README.md`: the release's two commands become three (`just release`, the push, `just published <version>`); a rerun by hand for TestPyPI's lag is no longer advised where the waits cover it; the new `just lock` named where a floor move is described (FR-007, Constitution X)
- [X] T016 `just test` to a log: none skipped, the type check 0 errors, the golden unchanged; measure the budget and write the plan's "Actual" with a reason for any figure outside its range
- [X] T017 Walk the quickstart, steps 1 to 3, and record each result (step 2 asks TestPyPI, read-only)
- [X] T018 Run `/speckit-converge 001`; complete any task it appends, and record what it found
- [X] T019 Bring the specification's own files up to date: `spec.md`'s status line and row 1 of `specs/README.md`, with the date
- [X] T020 **MERGE (the operator's word)**: commit and push the branch; once its CI passes, squash-merge it into `develop` with git-flow (`--squash --keep --push`), the message the outcome, `---`, the plan verbatim; `develop`'s CI passes on the merge
- [X] T021 Record that no release applies (plan D4: tooling only), and that SC-001 and SC-002 are recorded at the next floor move and the next release; in cs-image-system's `REMINDERS.md`, the "After specification 015" outcome names this specification (the change made there, with the operator's word)
- [X] T022 Mark specification 001 **complete** in `spec.md`'s status line and row 1 of `specs/README.md` once T017 to T021 hold, with the date

---

## Dependencies & Execution Order

- **Phase 1**, then **Phase 2** (the script) blocks every story.
- **US1** (T006-T008), **US2** (T009-T011) and **US3** (T012-T014) each
  need Phase 2; US2 reuses US1's `--floors`; US3 is independent of both
  but shares `tests/tooling/test_installable.py` (edit in turn).
- **Phase 6** after the stories; T020 the operator's word.

## Parallel Opportunities

- T012 beside US1 when written in the release's own test file.
- T015 beside T016's preparation.

## Implementation Strategy

- **MVP**: Phases 1 to 3: the question, the wait, and the locks.
- Then CI's install, the release's waits, the documents, the proof,
  convergence and the merge.

---

## Phase 7: Convergence

- [X] T023 Make `just init` (which CI runs) and `just lock-upgrade` wait for what the lock names, not only the floors: `scripts/installable --locked` reads `uv.lock`'s packages whose source is the TestPyPI index and asks each as `<name>==<locked version>` (alone, with `--no-deps`, read from the lock and never restated); `init` waits on them (10 minutes) before `uv sync --locked`; `lock-upgrade` waits on them after its `uv lock --upgrade`, so a newer release it just locked is installable before anything installs it; tests under the stand-in with a lock naming a version above the floor per FR-001, US2/AC1 (partial)
- [X] T024 Amend FR-004 and its edge case (`spec.md`), research R2 and `contracts/installable.md`'s exit-3 row with a dated note: uv words "no such version" and "a range no version meets" as it words TestPyPI's lag ("No solution found"), so these are waited on to the bound and then reported with the installer's reason, as cs-image-system's `index-knows` does; exit 3 is a question uv will not parse, and wrong usage per FR-004 (contradicts)
- [X] T025 Make the documents and the comments say exactly what is waited on: the `lock-upgrade` comment in the `Justfile`, `README.md` (~76-81) and `docs/RELEASING.md` (~30-32) name the floors, the lock's TestPyPI-sourced versions (T023) and `just published`, and say that `lock-upgrade` may still keep an older release when TestPyPI has not yet listed the newest (it is not waited on: nothing says which release is the newest); research R4 and plan D2 get a dated note for T023 per FR-007, Constitution X (partial)

---

## Phase 8: Convergence

- [X] T026 When `just lock-upgrade`'s second wait (after its `uv lock --upgrade`) reaches its bound, its last line says `uv.lock` has already been rewritten, not that nothing was changed (a flag of `scripts/installable` for a caller that has already changed something, or a line the recipe prints on failure), with a test under the stand-in that the line names the lock as written per FR-003, contracts/installable.md (contradicts)
- [X] T027 Correct `contracts/installable.md`'s `just release` row: it waits for the root manifest's floors (`--floors`, 10 minutes) before its bump and its `uv lock`, not "the same" as `init` (which waits for the lock's versions) per Constitution X, research R4 (contradicts)
- [X] T028 (added by the lead, 2026-12-04, from the Okta plugin's second converge run, which found it in the same design here) Before `just lock-upgrade`'s `uv lock --upgrade`, wait (10 minutes, each asked alone with `--no-deps`) on the root manifest's system ranges as written, so uv asks for the newest version each range allows and a listed-but-not-yet-served release is waited on; a stand-in test; correct plan D2/research R4, `docs/RELEASING.md`, `README.md` and the `Justfile` comment where they say only a not-yet-listed release is not waited on per FR-001 ("the lock recipes"), research R1, FR-007 (partial)
