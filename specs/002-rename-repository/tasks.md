# Tasks: The Google Cloud family is named gcp: its repository, its packages and its provider word

**Input**: [spec.md](spec.md), [plan.md](plan.md),
[research.md](research.md), [data-model.md](data-model.md),
[contracts/names.md](contracts/names.md),
[contracts/first-release.md](contracts/first-release.md),
[quickstart.md](quickstart.md)

**Tests**: requested (the plan's Delivery order, step 2). Written first
and seen to fail on the unrenamed tree (Constitution II and IX).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, nothing unfinished it
  depends on)
- **[Story]**: the user story it serves (US1 to US3). A task with no
  label in Phases 7 and 8 serves the live check (FR-013) or the records.
- Every path is relative to the repository root.

## Working rules

- The work is on `feature/002-rename-repository`, from `develop` at
  `d3b2c57` (the specification and the plan).
- Nothing is committed, pushed, merged, released or published unless
  the operator asks. A task marked **MERGE** or **RELEASE** is done on
  the operator's word. A task marked **THE OPERATOR'S** changes GitHub,
  TestPyPI or Google Cloud IAM and is run by the operator alone: its
  record is written from what the operator reports and from a read-only
  check.
- Nothing here changes another repository, the reference configuration
  or any access (FR-008, FR-010, FR-013).
- A name has one form at a time: nothing registers, ships or documents
  a former form as an alias (FR-005, plan D2).
- What stays (FR-004, research R2): the service words (`gcs`,
  `tofu-gce`, `tf-gcp`, `tf-gcp-pd`, `tf-gcp-gcs`, `tf-gcp-filestore`);
  the bootstrap section's name (`gcp`); the Terraform modules' names;
  every source file's own name; `gcloud` wherever it names Google's
  command-line tool; the fixture runtime's name, `gcloud-east1`.
- The golden is never regenerated (`just golden-regen` is not run). Its
  left side is the tree `tests/golden` at `e42b11b`. A file that moves
  is read whole and explained in the records before anything else goes
  on.
- History keeps its words: `specs/001-installable-rule/`, this
  specification's own files, `docs/RELEASING.md`'s correction of
  2026-12-04 and the constitution's record of its amendments.
- No test asserts a sentence (Constitution IX): assert what is refused
  and the fields the refusal carries.
- `just release` is run with no upload token in the environment (plan
  D3): `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release ...`.
  The operator's shell holds `TEST_PYPI_TOKEN` (its name seen
  2026-12-06, its value never read), and with it `scripts/release`
  uploads its local build before the tag, which is the alternative the
  plan refused.
- The one token this specification uses is typed at quickstart box 12's
  prompt. It is never read, echoed, stored or written into a record.
- No record holds a Google Cloud project number (Constitution V).
- Run every `just` and `uv` command with cs-image-system's virtual
  environment off the `PATH` (`unset VIRTUAL_ENV`).
- Times: `just test` takes about 2 minutes; `just full-test` about 3
  (156 s on 2026-12-06, T038).
- Records written after the merge (Phases 7 and 8) are made on the kept
  branch after it takes `develop`, and reach `develop` on the operator's
  word.

## Records

Filled in as tasks complete.

| Task | Record |
| --- | --- |
| T001 | 2026-12-06. On `feature/002-rename-repository` at `05605ee` (the start commit), clean; `d3b2c57` is an ancestor. `develop` had by then taken the tasks as its own squash, `a4ce9cd`, which the branch does not hold: the two trees are the same (`f08e134d`), and the branch takes `develop` right after its first commit, which is the operator's word, by a merge that keeps the branch's tree (`git merge -s ours develop`): `develop`'s tree is the branch's own at its start, so the merge brings no content, and a plain merge is refused while the index holds the staged renames. |
| T002 | `just test`: exit 0 in 110 s; 211 passed, none skipped; the type check at 0 errors, 0 warnings. |
| T003 | Every figure is the plan's: 19 files, 3,161 lines; `scripts/` 463; the `Justfile` 137; test lines 5,199; 211 collected; 48 golden files; `e42b11b:tests/golden` is `9d8c8acf69933516b977dedaf93f9982beb7a409`. |
| T004 | Written before any name moved: the fixture's runtime `type: gcp` (its name and aliases as they were), the four `QUALIFIED` rows and the four module assertions, the golden test's three families. |
| T005 | Written before any name moved: four `FORMER` rows (instance, storage, state, runtime) in place of the two older ones, and `test_the_former_runtime_word_is_refused_carrying_the_registered_words` with the cases `gcloud` and `gcloud-runtime/gcloud`. It asserts the refusal's type (`UnknownTypeError`, by `type(...) is`, so the engine is not imported), its `word`, that `gcp` is in its `registered`, and that no file was written; no sentence. |
| T006 | Seen to fail on the unrenamed tree: 12 failed, none passed. The reason is the stated one: `runtime type 'gcp' is unknown: no installed plugin registers it ... the installed plugins register gcloud`. |
| T007 | Moved with `git mv`: the three directories and the three import packages, 57 renames staged, no file's own name changed. |
| T008 | Done as written; the version stays 0.2.3. |
| T009 | Done as written; the pin is `cs-image-system-gcp-runtime-plugin==0.2.3`. |
| T010 | Done as written. |
| T011 | Done as written. The opening comment now says how an operator installs is said once, in `README.md` ("Installing"); no floor moved. |
| T012 | Done as written, **with one thing the plan did not see**. `GCPCLIVersionChecker.csis_name()` returned the runtime word's constant, and a version checker is found by the name of the executable it checks: moving that constant to `gcp` alone would have left an executable declared `gcloud` with no checker (FR-004). The checker now returns its own constant, `GCLOUD = "gcloud"` (three lines, inside the Budget's five); `tests/pipeline/test_version_checks_gce.py` holds it and passes. The plan's Budget says the same. |
| T013 | Done as written: the imports and the comments; `_gcloud()` and the `"gcloud"` it returns stay. |
| T014 | Done as written: `GCP_RUNTIME_TYPE = "gcp"` in its three uses. |
| T015 | Done as written. The `full-test` comment now says the one leg `scripts/full-test-legs` holds; the `Justfile` stayed at 137 lines here (138 after T033). |
| T016 | Done as written; `ci.yml` is unchanged. |
| T017 | Done as written. |
| T018 | Done as written. Where a docstring says what was carried from cs-image-system-3, it now names no package by a word it did not have there ("the Google Cloud runtime's rows", "this family's"): a replaced name would have made that history false. `test_preflight_gce.py` now asserts the runtime's type `gcp` in the session line; `gcloud` there was true of any line through the runtime's name. A second runtime two tests declare, `gcloud-west1`, keeps its name: a runtime's name is the operator's (contracts/names.md). |
| T019 | Done as written. |
| T020 | `just lock`, then `just init`: both exit 0. The lock: three former names and the former workspace name removed, the four `gcp` names added, 84 other packages unchanged, no version of the system moved. `uv pip list` holds `0` distributions named `cs-image-system-gcloud`. |
| T021 | `just lint` and `just typecheck` exit 0 (0 errors); box 3: 12 passed; box 2 prints `golden: unmoved` alone. |
| T022 | First, on the installed system's starter: 9 failed, 1 passed (the starter writes `type: gcloud`, which no installed plugin registers). Then `_starter_copy` rewrites that one line in its copy's `cfg/runtime-builders.yml`, only where the former word stands alone as a `type:`, and its docstring says when the rewrite goes: 10 passed. The bootstrap section reads no runtime written `type: gcloud`. |
| T023 | Done as written: the title, the family's table, the namespaces, the 2026-12-04 record kept in its words and followed by this rename's own (a table of what was and what is, from 0.2.4), "Installing" as it is true at 0.2.4 (a virtual environment and `uv pip install` from TestPyPI: the system without its extra, then the three `gcp` distributions; quickstart box 15's form). The `just full-test` line in "Building and testing" was corrected to the one leg. |
| T024 | Done as written. The names of the checker stay `gcloud`; the two links to the configuration reference use the heading T027 gave it (`#the-gcp-runtime`). |
| T025 | Done as written. |
| T026 | Done as written. The failure item for a state type no plugin registers now links the README's install section instead of naming the system's extra. |
| T027 | The opening paragraph and the heading say the `gcp` runtime; `type: gcp`, the links and the namespaces were already moved with the names. `gcloud` stays where it is the executable's default (the field table) and in the fixture runtime's name. |
| T028 | Amendment 1.0.1, 2026-12-06: the title is `# cs-image-system-gcp-plugin Constitution`; the version line says `1.0.1` and **Last Amended** 2026-12-06; the record of amendments gained one entry above the first (the version change, that it is wording alone, the former title, the operator's approval in the specification's clarifications of 2026-12-06), and the 1.0.0 entry keeps its words. `git diff` shows those three places alone: 17 lines added, 2 changed. |
| T029 | `just test`: exit 0 in 122 s; 215 passed, none skipped; the type check at 0 errors. Box 2: `golden: unmoved`, the tree still `9d8c8acf`. Box 4 listed `.specify/memory/constitution.md`, `README.md`, `docs/RELEASING.md`, `tests/pipeline/starter_support.py` and `tests/pipeline/test_qualified_words.py`, and no other file. |
| T030 | `just pytest tests/pipeline/test_qualified_words.py -q`: 10 passed (the four former-namespace rows and the two former runtime words among them). `git grep -n 'gcloud' -- 'packages/*/pyproject.toml'` prints nothing. Under the packages' `src`, 51 lines hold the word `gcloud`, every one the command-line tool; the one registration among them is its version checker (T012). |
| T031 | Written with T023, in "Installing", under "What a configuration rewrites": the four rows of contracts/names.md; that a former word is refused and what each refusal names; that the system's line naming the `gcloud` extra is not to be followed ("**Do not follow that line.**"); and that the former and the new distributions are not installed together, with the command that removes the former. The three package READMEs link it. |
| T032 | Written first: `test_a_development_version_written_out_is_taken`, `test_a_word_of_neither_form_is_refused_with_nothing_changed` (three words) and `test_the_bump_writes_a_development_version_then_its_final_and_a_part_gives_a_final`. The bump case starts from the manifests' own version, so it holds after a release as well: from 0.2.3 it writes 0.2.4.dev1, 0.2.4, then `patch` gives 0.2.5. Seen to fail: 2 failed (the development version was refused as no version; the bump wrote `0.2.4` for `0.2.4.dev1`), 9 passed (the six there before, and the three words, which are refused before and after). |
| T033 | `scripts/release`: `VERSION` takes `X.Y.Z` or `X.Y.Z.devN`, the refusal's example names both, the docstring says the three forms (+5 lines). The bump configuration parses an optional `.dev<N>` and writes it when it is there; a part puts it back to none. The `Justfile`'s `release` comment says so (+1 line). 11 passed. Read in a scratch copy as well: from `0.2.4.dev1`, `patch` gives `0.2.5`, so the final after a development version is written out, which `docs/RELEASING.md` now says. |
| T034 | Boxes 6, 11 and 14 are v2, each `just release` run as `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release ...`, with the reason under each; no other box changed. |
| T035 | The names throughout; "Names, not to be mixed up" says they are the family's from 0.2.4 and links the README for the former ones; the top says the three forms a version takes; "Until 1.0" says PyPI holds none of the three names yet. "A project new to the index" keeps its correction of 2026-12-04 word for word and then gives the order in seven steps (the development version with no token in the environment; its run failing as expected; the run's own build uploaded with a token typed at a prompt, into a fresh directory, not the checkout's `dist/`; the publishers; the rerun; `just published`; the release). The fork section follows it and links the README for what the system's extra is called. |
| T036 | The release cases: 11 passed. `just lint` and `just typecheck`: exit 0, 0 errors. Box 6, in 34 s: `release: 0.2.3 -> 0.2.4.dev1: free on both indexes, untagged; published by the tag's push (no token here: the Publish workflow, by trusted publishing)`, then `release: dry -- ...; nothing was changed`. The status and both diffs, taken before and after the command, are the same byte for byte (96 status lines: this work's files, uncommitted). |
| T037 | `just test`: exit 0 in 137 s; 220 passed, none skipped; the type check at 0 errors; `golden: unmoved`. The Budget's "Actual" is in the plan: sources +3 (3,164), `scripts/` +5 (468), the `Justfile` +1 (138), 48 golden files, each inside its range; test lines +148 (5,347) and tests collected +9 (220) are above theirs, each with its reason there. |
| T038 | Walked on 2026-12-06, on the uncommitted tree. **Box 1**: `just test`, exit 0, 220 passed, none skipped (T037's run). **Box 2**: no file listed, then `golden: unmoved` (the diff is against the working tree, whose golden is `e42b11b`'s). **Box 3**: 12 passed. **Box 4**: the five files of its table and no other. **Box 5**: 196 lines. Google's command-line tool, 158 (the sources' 51, the package READMEs' 67, the tests' 28, the golden's 4, CI's 3, the fixture's executable entry 2, `README.md` 2, `docs/CONFIGURATION.md` 1); a record of history, 10 (`README.md`'s two rename records 6, `docs/RELEASING.md`'s correction 3, this specification's row in `specs/README.md` 1); what cs-image-system's extra is still called and installs, 7 (`README.md`, "Installing", the two lines that uninstall the former distributions among them); a former word written to be refused or rewritten, 19 (`README.md`'s table and refusals 8, `tests/pipeline/test_qualified_words.py` 9, `tests/pipeline/starter_support.py` 2). The other 2 are a runtime's own name, `gcloud-west1`, a second runtime `tests/pipeline/test_gcp_runtime.py` declares (lines 623 and 741): contracts/names.md lets any name an operator chose stay, and the box's filter removes only the fixture's `gcloud-east1`. None of no kind. **Box 6** (v2): the plan line and `dry` as expected, in 34 s (T036); the status after it lists this work's uncommitted files, the same 96 lines as before it. **Box 7**: `just full-test`, exit 0 in 156 s: `test` (220 passed), then the low end of the SDK ranges in a fresh environment (the kit 0.2.0, the contract 0.5.0, the system 0.1.11; 31 passed), `full-test: passed`. The box now carries the time (v2). |
| T039 | 2026-12-06, by an independent reader that only read (no edit, no test, no script; the working tree, since nothing is committed). The checksum of this file before the append: sha256 `4149d662bffb084cf15f1b9bc80e3ab3e00afacfd573bec2a21c913250ad37ee`. Its first line: the core ask is met. Two findings, both LOW: one of behaviour (a development version numbered 0, T053) and one of wording (a working rule's time, T054). Each was put to a refuter, the implementing session: the first by running the real bump for `0.2.4.dev0` on a scratch copy of the manifests, which wrote `0.2.4` (confirmed); the second by reading the line (confirmed). It checked 13 requirements, 6 success criteria, 11 acceptance scenarios, 9 decisions, tasks T001 to T038 and the constitution's 10 principles, and both contracts row by row. Two things it noted outside a finding were acted on: quickstart boxes 15 and 16 named the system's 0.1.18.dev1 as its newest, and 0.1.19.dev1 was released later the same day (both boxes are v2); and it could not tell by reading whether `tests/pipeline/test_preflight_gce.py` held the runtime's type or any `gcp` in the line, so the test now asserts the type's own place, `(gcp, `. Row 2 of `specs/README.md`: ❌ (the run appended tasks), last check 2026-12-06. |
| T040 | The specification's status line says implemented on its branch, with the task count and what is open; row 2 of `specs/README.md` says in progress (42 of 54), 54 tasks, the converge mark and its date. |
| T053 | The case first: `0.2.4.dev0` among the words of neither form, 1 failed (it was taken as a version), 11 passed. Then `VERSION` takes a development version from `.dev1` (`(\.dev[1-9]\d*)?`), the docstring and `docs/RELEASING.md` say numbered from 1: 12 passed in the file, and `just release 0.2.4.dev0 test yes` refuses it. After it, `just full-test`: exit 0 in 139 s, 221 passed, none skipped, 0 type errors, the low end 31 passed; `golden: unmoved`; box 4 lists its five files; box 5 still 196 lines; the dry form for `0.2.4.dev1` plans as before. The plan's Actual says +6 for `scripts/` and 221 collected. |
| T054 | The working rule now says `just full-test` takes about 3 minutes (156 s on 2026-12-06, T038). |
| T041 | 2026-12-06, on the operator's words ("commit and push the gcp rename", then "merge the gcp rename"). The branch's two commits, pushed: `2f5eae8` (the implementation: T001 to T040, T053 and T054) and `4b58a50` (the branch taking `develop` by `git merge -s ours`, the two trees being equal where the branch started). The branch's CI run 47716500030 passed on `4b58a50`: `verify` success, `live` skipped, as it is on every push. Squash-merged with git-flow (`--squash --keep --push`): one commit on `develop`, `f0397a1` ("Spec 002: the Google Cloud family is named gcp": the outcome, `---`, the plan verbatim). `git diff develop feature/002-rename-repository` is empty; the branch is kept, here and on origin (at `4b58a50` when it was merged). `develop`'s CI run 47717469311 passed on `f0397a1`: `verify` success, `live` skipped. No `Publish` run started: the newest is still 47351211979, for `v0.2.3` (2026-12-04), and origin's newest tag is `v0.2.3`. |
| T042 | 2026-12-06 (2026-12-07 01:48 UTC), by the operator (quickstart box 8, "Box 8 is done"). Read afterwards, changing nothing: `gh api repos/infrastructurebuilder/cs-image-system-gcp-plugin --jq .full_name` answers `infrastructurebuilder/cs-image-system-gcp-plugin`, and the same call on the former address `infrastructurebuilder/cs-image-system-google-cloud` answers `infrastructurebuilder/cs-image-system-gcp-plugin` through the redirect. This checkout's `origin` is `git@github.com:infrastructurebuilder/cs-image-system-gcp-plugin.git`, and `develop` (`2e6477b`) and the kept branch (`68d49a5`) are read there. As research R9 read them: the default branch is `develop`, the repository public, the environments `pypi` and `testpypi`, and the two secrets' names `GCP_SERVICE_ACCOUNT` and `GCP_WORKLOAD_IDENTITY_PROVIDER`. Until T043 the `live` job cannot sign in to Google Cloud from the new name; no `live` run was dispatched in between. |
| T043 | 2026-12-06, by the operator (quickstart box 9, its output given to the session). After the change the provider `github` of the pool `github` has the condition `assertion.repository in ['infrastructurebuilder/cs-image-system-testconfig', 'infrastructurebuilder/cs-image-system-gcp-plugin']`. The service account `csis-github-readonly` has two members under `roles/iam.workloadIdentityUser`: the pool's `attribute.repository/infrastructurebuilder/cs-image-system-gcp-plugin` and `attribute.repository/infrastructurebuilder/cs-image-system-testconfig`. The member for `cs-image-system-google-cloud` was still listed after the new one was added and is gone after the removal; the box's own check, its last line, names it nowhere. The reference's entry is in the condition and among the members, untouched. The project number the output prints is left out of this record. The change created nothing and costs nothing. |
| T044 | 2026-12-06, on the operator's word ("run box 10"): one dispatched run of CI with `live=true` on the renamed repository's `develop` (`2e6477b`), run 47732056814, 2026-12-07 01:54 to 01:57 UTC (148 s), conclusion success. Under `live`, `Federated Google Cloud credentials` and `Live tests` succeeded, and no step of either job was skipped; `verify` passed too. A first dispatch attempt failed before reaching GitHub (a TLS handshake timeout) and started no run; the newest dispatched run was read before and after to show it. The live tests read Google Cloud and create nothing, so nothing billable was left standing. |
| T045 | 2026-12-06, on the operator's word ("release 0.2.4.dev1"), from a clean `develop` at `2e6477b`, with neither `UV_PUBLISH_TOKEN` nor `TEST_PYPI_TOKEN` in the environment. The dry form first: its plan line says `0.2.3 -> 0.2.4.dev1: free on both indexes, untagged; published by the tag's push (no token here ...)`. Then `just release 0.2.4.dev1` (262 s): `full-test` passed (221 tests, then the low end of the SDK ranges, 31 passed), commit `ae17468` (`release 0.2.4.dev1`) and tag `v0.2.4.dev1`; nothing uploaded from here. `git push origin HEAD v0.2.4.dev1`. The `Publish` run 47733022003: `success  build`, `failure  testpypi`, the index answering `invalid-publisher` ("valid token, but no corresponding publisher"), the refusal this step expects; the three `gcp` projects still answer 404 on TestPyPI afterwards, so nothing was uploaded. The run's `dist` artifact (332,637 bytes) is kept until 2027-03-07, for T046. `develop`'s CI run 47733021695 passed on `ae17468` (`verify` success, `live` skipped). The kept branch then took `develop` (`b2f44fb`), its own record files kept, since they hold every record `develop`'s do. |
| T046 | 2026-12-06, by the operator (quickstart box 12, its output given to the session). Publish run 47733022003's own `dist` artifact was downloaded and its six files (three wheels, three source archives of 0.2.4.dev1) uploaded to TestPyPI with a token typed at the prompt, in no file and no history, unset by the line that used it. The three projects then answered `200`: `cs-image-system-gcp-runtime-plugin`, `cs-image-system-gcp-tofu-plugin`, `cs-image-system-gcp-state-plugin`, each holding 0.2.4.dev1 alone (read afterwards from the index). The operator then gave each project its trusted publisher in the browser (owner `infrastructurebuilder`, repository `cs-image-system-gcp-plugin`, workflow `publish.yml`, environment `testpypi`), told to the session as "publishers added"; a publisher is shown only to a signed-in owner, so the evidence that each names it is T047's rerun, which signs in through it. |
| T047 | 2026-12-06, on the operator's word ("run box 13"). Publish run 47733022003's failed job rerun (attempt 2): `success  testpypi`, `success  build`, the trusted-publisher sign-in accepted for all three projects and every one of the six files found `already exists, skipping`. No 403 and no second try. `just published 0.2.4.dev1` (37 s): `published: 0.2.4.dev1 is published and installable: cs-image-system-gcp-runtime-plugin==0.2.4.dev1 cs-image-system-gcp-tofu-plugin==0.2.4.dev1 cs-image-system-gcp-state-plugin==0.2.4.dev1`. |
| T048 | 2026-12-06, on the operator's word ("release 0.2.4"), after T047's run was green for all three. From a clean `develop` at `ae17468`, with neither `UV_PUBLISH_TOKEN` nor `TEST_PYPI_TOKEN` in the environment; the dry form's plan line: `0.2.4.dev1 -> 0.2.4: free on both indexes, untagged; published by the tag's push`. `just release 0.2.4` (270 s): `full-test` passed (221 tests, then the low end of the SDK ranges, 31 passed), commit `eb3e9dc` (`release 0.2.4`) and tag `v0.2.4`; nothing uploaded from here. `git push origin HEAD v0.2.4`. The `Publish` run 47738202568: under `testpypi`, `success  Publish to TestPyPI`, every step of both jobs a success, no token anywhere. `just published 0.2.4` (66 s): `published: 0.2.4 is published and installable: cs-image-system-gcp-runtime-plugin==0.2.4 cs-image-system-gcp-tofu-plugin==0.2.4 cs-image-system-gcp-state-plugin==0.2.4`. Every run the release started is green: Publish 47738202568, CI 47738202605 on the tag, CI 47738202095 on `develop` (`verify` success, `live` skipped). The kept branch then took `develop`. |
| T049 | 2026-12-06, on the operator's word ("finish the gcp rename"). Box 15 as v2 did not pass: both copies failed before any word was read, the shell's own `CSIS_CONFIG_IDENTITY` unable to open the fixture's encrypted values; with the fixture's identity the new words still exited 1, an offline `validate` refusing the runtime's network `default` until `meta-state/runtime-facts.yaml` records it. The box is corrected to v3 (the fixture's own identity, as the family's live test uses; the new words validated `--online`, which reads the project's networks under the operator's Google Cloud session and creates nothing) and walked again exactly as written, in zsh, in a scratch folder (27 s): `new words: exit 0`; `2` lines naming `cs-image-system[gcloud]` for the copy written `type: gcloud` (the system's refusal, until cs-image-system's own change); `0` files generated. Installed: `cs-image-system` 0.1.19.dev1 without its `gcloud` extra, and the three `gcp` distributions at 0.2.4 from TestPyPI. Nothing billable was created. |
| T050 | 2026-12-06. Box 16, corrected to v3 for the same identity, walked exactly as written (16 s), with `cs-image-system[gcloud]` 0.1.19.dev1 (the three former distributions at 0.2.3) and the three `gcp` distributions at 0.2.4 in one environment. `validate` exits 1, `Validation failed with 1 error(s)`, and the system's own line is: `type 'gcs' is ambiguous under state_backend_model: 2 plugins register it; write one of gcloud-state/gcs, gcp-state/gcs` (research R5's first answer). The README's warning (T031: the former and the new distributions are not installed together; remove the former first, or install the system without its `gcloud` extra) says what this shows and promises no particular message: it is exact, and nothing was corrected. |
| T051 | 2026-12-06, read-only, changing nothing elsewhere. On TestPyPI the three former projects' newest version is still 0.2.3 (`cs-image-system-gcloud-runtime-plugin`, `-gcloud-tofu-plugin`, `-gcloud-state-plugin`). The three `gcp` projects' descriptions at 0.2.4 hold no link into `cs-image-system-3/blob/develop/packages/aws-` (0, 0, 0), and link the AWS family's own repository (1, 8 and 1 times). Still owed, each that repository's own change (the plan's Elsewhere): cs-image-system's `gcloud` extra and `all`, its words table and its line for `type: gcloud`, its scripts naming released families, the starters `standard-gce` and `complete` and the skeleton, one test's import, its documents, nine package READMEs and `REMINDERS.md`, by a specification of its own; there, specification 007's T085 can now be done, 0.2.4 carrying the corrected links; links into this repository's `packages/gcloud-*` paths in cs-image-system and the AWS family, broken since the merge until repointed; the reference's `type: gcloud`, by its own specification with the system's release that carries the rename; the five starter repositories, regenerated at cs-image-system's release; cs-image-system-azure-plugin's type-check path, when that file is next touched. |
| T052 | 2026-12-06. The six conditions of the constitution's definition of done, each shown by a record: 1. every task, T001 to T054, checked and recorded here; 2. the converge run (T039) came after the last implementation, and the two tasks it appended (T053, T054) are done; 3. the quickstart's sixteen boxes walked and recorded (boxes 1 to 7 before the merge, T036 to T038; 8 to 14 as T042 to T048; 15 and 16 as v3, T049 and T050), each passing; 4. the squash-merge `f0397a1`, the branch `feature/002-rename-repository` kept, here and on origin (the records after the merge reach `develop` on the operator's word, as this file's working rule says); 5. 0.2.4.dev1 and 0.2.4 published, every run they started green, the development version's rerun (47733022003, attempt 2) among them; 6. the status line of `spec.md` and row 2 of `specs/README.md` say complete, with the date, and **Released in** 0.2.4. The index's Converged mark stays ❌ by its own rule (the one run appended tasks); the condition of done is met because the appended tasks are done. |

---

## Phase 1: Setup

- [X] T001 Confirm the checkout is on `feature/002-rename-repository`, holds `develop`'s `d3b2c57`, and has no change but `specs/002-rename-repository/tasks.md` and `specs/README.md`; record the start commit
- [X] T002 Run `just test` before any change and record its result (the baseline: 211 tests, none skipped, the type check at 0 errors)
- [X] T003 Measure the left side of the Budget in `specs/002-rename-repository/plan.md` and record each figure beside the plan's: the 19 `.py` files under `packages/*/src` (3,161 lines: `git ls-files 'packages/*/src/**/*.py' | xargs cat | wc -l`), `scripts/` (463), the `Justfile` (137), the test lines (5,199: `git ls-files 'tests/**/*.py' 'tests/*.py' 'packages/*/tests/*.py' | xargs cat | wc -l`), the tests collected (211), the golden's files (48) and its tree id (`git rev-parse e42b11b:tests/golden`, expected `9d8c8acf69933516b977dedaf93f9982beb7a409`); a figure that differs from the plan's is recorded with the difference

---

## Phase 2: Foundational (the tests, first)

**Purpose**: the new words and the refusals written as tests before any
name moves, and seen to fail (the plan's Delivery order, step 2). T005
is User Story 2's proof; it sits here because it must be seen to fail
on the unrenamed tree.

- [X] T004 Write the new forms first: in `tests/fixture/cfg/runtime-builders.yml` the runtime's `type: gcloud` (line 8) becomes `type: gcp` (its name `gcloud-east1` and its aliases stay); in `tests/pipeline/test_qualified_words.py` the `QUALIFIED` rows become `gcp-runtime/gcp`, `gcp-tofu/tofu-gce`, `gcp-tofu/tf-gcp-pd` and `gcp-state/gcs`, and the four module assertions become `cs_image_system.gcp_runtime`, `cs_image_system.gcp_tofu_plugin` (twice) and `cs_image_system.gcp_state_plugin`; in `tests/pipeline/test_golden.py` (lines 29 and 30) the families become `gcp_runtime`, `gcp_tofu_plugin` and `gcp_state_plugin`
- [X] T005 Write the refusals first (User Story 2; FR-005, research R4, plan D6), in `tests/pipeline/test_qualified_words.py`: the `FORMER` rows become four, each a word in a former namespace with the installed form and the bare word its refusal carries: `gcloud-tofu/tofu-gce` (`gcp-tofu/tofu-gce`, `tofu-gce`), `gcloud-tofu/tf-gcp-pd` on the storage builder `gcp-pd` (`gcp-tofu/tf-gcp-pd`, `tf-gcp-pd`), `gcloud-state/gcs` (`gcp-state/gcs`, `gcs`) and `gcloud-runtime/gcp` on the runtime `gcloud-east1` (`gcp-runtime/gcp`, `gcp`); the two older rows (`tf-gcp/tofu-gce`, `gcs-state/gcs`) are removed; one new test, with the two cases `gcloud` and `gcloud-runtime/gcloud` written as the runtime's `type:`, asserts that the load is refused by an `UnknownTypeError` that is not an `UnknownPrefixError`, that its `word` is the word as written and its `registered` holds `gcp`, and that nothing was generated under the copied configuration; the module's docstring names the `gcp` namespaces and the former ones as refused; no assertion reads the refusal's sentence
- [X] T006 Run `just pytest tests/pipeline/test_qualified_words.py tests/pipeline/test_golden.py -q` on the unrenamed tree and record that it fails, with the counts and the reason (no installed plugin registers `gcp` yet); nothing else is run until Phase 3 has moved the names

**Checkpoint**: the tests say what the rename must make true, and fail.

---

## Phase 3: User Story 1 - The family is gcp everywhere (Priority: P1) 🎯 MVP

**Goal**: the three distributions, their directories and import
packages, their entry points, the runtime's type word and the key of
its image-source blocks say `gcp`, in the sources, the manifests, the
workflow, the scripts, the tests and the documents; the golden does not
move by one byte.

**Independent Test**: `just test` passes with the fixture's runtime
written `type: gcp`; `git diff e42b11b -- tests/golden` prints nothing;
the strict search of quickstart box 4 lists only the files its table
allows.

### The moves and the names

- [X] T007 [US1] Move the three directories and the three import packages with `git mv`, so their history follows, changing no file's own name: `packages/gcloud-runtime-plugin` to `packages/gcp-runtime-plugin` and, inside it, `src/cs_image_system/gcloud_runtime` to `src/cs_image_system/gcp_runtime`; `packages/gcloud-tofu-plugin` to `packages/gcp-tofu-plugin` and `src/cs_image_system/gcloud_tofu_plugin` to `src/cs_image_system/gcp_tofu_plugin`; `packages/gcloud-state-plugin` to `packages/gcp-state-plugin` and `src/cs_image_system/gcloud_state_plugin` to `src/cs_image_system/gcp_state_plugin`; `git status --short` shows the renames
- [X] T008 [P] [US1] In `packages/gcp-runtime-plugin/pyproject.toml`: the name `cs-image-system-gcp-runtime-plugin`; the description says the `gcp` runtime type; `Repository` and `Package README` name `infrastructurebuilder/cs-image-system-gcp-plugin` and `packages/gcp-runtime-plugin/README.md`; the entry points of contracts/names.md: under `cs_image_system.plugins.runtime`, `gcp = "cs_image_system.gcp_runtime.main:initialize"` (was `gcloud`); under `cs_image_system.bootstrap`, `gcp = "cs_image_system.gcp_runtime.bootstrap:gcp_section"` (its name unchanged); under `cs_image_system.modules`, `modules = "cs_image_system.gcp_runtime:tfmodules"`; the version stays 0.2.3
- [X] T009 [P] [US1] In `packages/gcp-tofu-plugin/pyproject.toml`: the name `cs-image-system-gcp-tofu-plugin`; the exact pin `cs-image-system-gcp-runtime-plugin==0.2.3`; the two URLs; under `cs_image_system.plugins.instance`, `gcp-tofu-plugin = "cs_image_system.gcp_tofu_plugin.main:initialize"` (was `gcloud-tofu-plugin`)
- [X] T010 [P] [US1] In `packages/gcp-state-plugin/pyproject.toml`: the name `cs-image-system-gcp-state-plugin`; the two URLs; under `cs_image_system.plugins.state`, `gcp_state_plugin = "cs_image_system.gcp_state_plugin.main:initialize"` (was `gcloud_state_plugin`)
- [X] T011 [P] [US1] In the root `pyproject.toml`: the name `cs-image-system-gcp-plugin-workspace`; the three names in the `dev` group and in `[tool.uv.sources]`; the bump configuration's third file entry (`packages/gcp-tofu-plugin/pyproject.toml`, searching for and writing `"cs-image-system-gcp-runtime-plugin==<version>"`); the three `testpaths` and the three pyright `extraPaths`; the opening comment no longer says how an operator installs (it named `cs-image-system[gcloud]`) and points at the README's install section; the version stays 0.2.3 and no floor moves
- [X] T012 [P] [US1] In `packages/gcp-runtime-plugin/src/cs_image_system/gcp_runtime/`: the runtime's registered word is `gcp` (`GCP_RUNTIME` in `gcp_runtime_builders.py`, `GCP` in `gcp_runtime_models.py`); `image_source_package` is `cs_image_system.gcp_runtime`; the provider-specific image registers under `gcp` (`gcp_provider_specific_image.py`); the bootstrap section's three reads of a tree's runtime by its type ask for `gcp` (`bootstrap.py`: `runtime_of_type` twice, the comparison with a runtime's `type` once); the test support finds a fixture's runtimes by the type `gcp` (`testing.py`, three places); the five `gcloud:` keys of `data/image-sources.yml` become `gcp:`; every import, docstring and comment names `cs_image_system.gcp_runtime`. What names Google's command-line tool stays: `facts.probe(["gcloud", ...])`, `executable: str | None = "gcloud"`, `get_executable() or "gcloud"`, `gcloud_binary`, and `~/.config/gcloud` in `session.py`
- [X] T013 [P] [US1] In `packages/gcp-tofu-plugin/src/cs_image_system/gcp_tofu_plugin/`: the imports of `cs_image_system.gcp_runtime` in `tf_gce_instance_builder.py` and `tf_gcp_storage_builder.py`, and every docstring or comment that names a package or the runtime's word; `_gcloud()` and the `"gcloud"` it returns name the command-line tool and stay
- [X] T014 [P] [US1] In `packages/gcp-state-plugin/src/cs_image_system/gcp_state_plugin/gcs_state_builder.py`: the state plugin's copy of the runtime's word becomes `GCP_RUNTIME_TYPE = "gcp"` (was `GCLOUD_RUNTIME_TYPE = "gcloud"`), in its three uses; the docstrings and comments of the package's four files name the `gcp` packages
- [X] T015 [P] [US1] In the `Justfile`: `packages := "gcp-runtime-plugin gcp-tofu-plugin gcp-state-plugin"`, and the `full-test` comment says the one leg `scripts/full-test-legs` holds (the low end of the SDK ranges), not two starter legs it does not hold; in `scripts/release`: `NAMES` and the docstring; in `scripts/full-test-legs`: `PACKAGES`
- [X] T016 [P] [US1] In `.github/workflows/publish.yml`: the `build` job's condition names `infrastructurebuilder/cs-image-system-gcp-plugin`, and the step "The tag is the family's version" reads `packages/gcp-runtime-plugin/pyproject.toml`; `.github/workflows/ci.yml` names only Google's command-line tool and is unchanged
- [X] T017 [P] [US1] In the packages' own tests (`packages/gcp-runtime-plugin/tests/test_gcp_provider_specific_image.py`, `test_gcp_utils.py` and `test_keeps_to_the_surface.py`; `packages/gcp-tofu-plugin/tests/test_keeps_to_the_surface.py` and `test_storage_variables.py`; `packages/gcp-state-plugin/tests/test_gcs_backend.py` and `test_keeps_to_the_surface.py`): the imports, the package path each surface check holds, the name the provider-specific image registers under (`gcp`), and the docstrings
- [X] T018 [P] [US1] In the 21 files of `tests/pipeline/` beside Phase 2's two (`family.py`, `test_aws_parity_gce.py`, `test_bake_user_gce.py`, `test_bootstrap_gcp.py`, `test_configuration_ownership_gce.py`, `test_docs_image_sources_gce.py`, `test_ephemeral_gce.py`, `test_gce_cycle.py`, `test_gcp_runtime.py`, `test_image_sources_gce.py`, `test_leaves_the_process_alone.py`, `test_mount_verification.py`, `test_names_gce.py`, `test_os_types_gce.py`, `test_power_state_gce.py`, `test_preflight_gce.py`, `test_public_safe_gce.py`, `test_registration_namespaces_gce.py`, `test_state_query_gce.py`, `test_vendor_images_gce.py`, `test_version_checks_gce.py`): the imports of the three import packages; the namespaces (`gcp-runtime`, `gcp-tofu`, `gcp-state`); the paths under `packages/gcp-runtime-plugin`; an image-source block's key (`gcp:`); the runtime's type word where a test writes or reads it (in `test_preflight_gce.py`, lines 33, 39 and 55, read each); the test names and docstrings that name a package. `gcloud-east1` stays, and so does every `gcloud` that is the command-line tool (the probes in `test_bootstrap_gcp.py`)
- [X] T019 [P] [US1] In `tests/tooling/`: `test_installable.py` (the family's three names near line 33; the scratch manifest's and the scratch lock's names and editable path near lines 214, 280 and 282), `test_publish_commands_parse.py` (the stand-in wheel's name) and `test_release_refuses_a_held_version.py` (the three names) say the `gcp` distributions
- [X] T020 [US1] Run `just lock`, then `just init` (each waits 10 minutes at most, usually under one), so the environment loses the former editable installs before anything runs: both namespaces installed at once is research R5's collision. Check that `uv pip list 2>/dev/null | grep -c 'cs-image-system-gcloud'` prints `0` (read the number: the status is 1 on `0`) and that `git diff uv.lock` moves the family's names alone and no version of the system
- [X] T021 [US1] Checkpoint, the golden (FR-006): `just lint` and `just typecheck` (0 errors); `just pytest tests/pipeline/test_qualified_words.py tests/pipeline/test_golden.py -q` passes (quickstart box 3); `git diff --stat e42b11b -- tests/golden; git diff --quiet e42b11b -- tests/golden && echo "golden: unmoved"` prints `golden: unmoved` alone (box 2). A file listed is read whole and explained in the records before anything else goes on
- [X] T022 [US1] The starter copy (plan D5, research R6): first run `just pytest tests/pipeline/test_bootstrap_gcp.py tests/pipeline/test_bootstrap_coverage_gce.py -q` and record that the tests reading the installed system's `standard-gce` starter fail (it writes `type: gcloud`); then, in `tests/pipeline/starter_support.py`, `_starter_copy` rewrites `type: gcloud` to `type: gcp` in its copy's `cfg/runtime-builders.yml` alone, only where the installed starter still writes the former word, and its docstring says when the rewrite goes (when the floor on the system reaches the release whose starters write `gcp`); the bootstrap section itself reads no runtime written `type: gcloud` (plan D2); the two files pass

### The documents

- [X] T023 [P] [US1] `README.md`: the title `cs-image-system-gcp-plugin`; the family's table (the three distributions, their import packages, the `gcp` runtime type, the entry points `gcp`, `gcp-tofu-plugin` and `gcp_state_plugin`, the links to `packages/gcp-*-plugin/README.md`); the namespaces (`gcp-runtime`, `gcp-tofu`, `gcp-state`) and their qualified examples; the record "Renamed on 2026-12-04, from release 0.2.3" keeps its words as history and is followed by this rename's own record (from 0.2.4: the three distributions, import packages and namespaces and the runtime's word, each former and new); "Installing" says what is true at 0.2.4 (FR-009): the three `gcp` distributions installed by name beside a release of the system installed without its `gcloud` extra, in the form quickstart box 15 proves, and that cs-image-system's extra names them from its own later release and is called `gcloud` until then (it installs the former distributions, at 0.2.3)
- [X] T024 [P] [US1] `packages/gcp-runtime-plugin/README.md`: the names throughout (the distribution, the import package, the namespace, `type: gcp` at the three places it writes a runtime's type, and the image-source table's key, which `tests/pipeline/test_docs_image_sources_gce.py` holds to the catalog); its install lines become a link to the README's install section at the new address (plan D7); the link to `aws-runtime-plugin` (near line 1260) points at `https://github.com/infrastructurebuilder/cs-image-system-aws/blob/develop/packages/aws-runtime-plugin/README.md` (cs-image-system's specification 007, T085); every `gcloud` that is the command-line tool stays
- [X] T025 [P] [US1] `packages/gcp-tofu-plugin/README.md`: the names throughout (`type: gcp` at the four places it writes a runtime's type; the qualified words); its install lines become the same link (plan D7); the three links into cs-image-system-3's AWS packages (near lines 17, 1205 and 1208) point at `https://github.com/infrastructurebuilder/cs-image-system-aws/blob/develop/packages/aws-tofu-ebs-instance-plugin/README.md` (twice) and `.../packages/aws-state-plugin/README.md` (T085); every `gcloud` that is the command-line tool stays
- [X] T026 [P] [US1] `packages/gcp-state-plugin/README.md`: the names throughout; its install lines become the same link (plan D7); the link to `aws-state-plugin` (near line 462) points at `https://github.com/infrastructurebuilder/cs-image-system-aws/blob/develop/packages/aws-state-plugin/README.md` (T085)
- [X] T027 [P] [US1] `docs/CONFIGURATION.md`: the runtime's type word (`type: gcp`), the qualified words (`gcp-runtime/gcp`, `gcp-tofu/<word>`, `gcp-state/gcs`) and the image-source key (`gcp:`); the `gcloud` executable stays
- [X] T028 [P] [US1] `.specify/memory/constitution.md`, the wording amendment 1.0.1 the operator approved (spec, Clarifications, 2026-12-06; FR-009, plan D9): the title becomes `# cs-image-system-gcp-plugin Constitution`; the version line says `1.0.1`, with the day the amendment is made as **Last Amended**; the record of amendments (the comment at the top) gains one entry naming the version change `1.0.0 -> 1.0.1`, the former title and the operator's approval of 2026-12-06; no principle and no other sentence changes (`git diff` shows the title, the version line and the record alone)
- [X] T029 [US1] Checkpoint: `just test` passes whole, none skipped, the type check at 0 errors (quickstart box 1, about 2 minutes); the golden is still unmoved (box 2); the strict search of box 4 lists only `README.md`, `docs/RELEASING.md` (its names wait for Phase 5; its correction of 2026-12-04 stays after it), `.specify/memory/constitution.md`, `tests/pipeline/test_qualified_words.py` and `tests/pipeline/starter_support.py`. Any other file is a statement left behind, corrected before the phase ends

**Checkpoint**: the tree is `gcp`; the acceptance tests pass; the golden
did not move.

---

## Phase 4: User Story 2 - An old configuration is told what changed (Priority: P2)

**Goal**: a configuration that writes the former runtime word or a
former namespace is refused at load by the system's own rules, with
nothing generated; the family adds nothing to answer for it, and the
install document says what to rewrite.

**Independent Test**: `just pytest tests/pipeline/test_qualified_words.py -q`:
the bare former word and each former namespace are refused, carrying
the registered words (`gcp` among them) or the installed form; nothing
is generated.

- [X] T030 [US2] Checkpoint, the refusals (FR-005, plan D2): `just pytest tests/pipeline/test_qualified_words.py -q` passes with T005's cases (the four former-namespace rows and the two former runtime words); record that nothing in the family answers a former word: `git grep -n 'gcloud' -- 'packages/*/pyproject.toml'` prints nothing, and no registration under `packages/*/src` names `gcloud` but as the command-line tool
- [X] T031 [US2] `README.md`, "Installing" (FR-009; User Story 2, scenario 3): the table of what a configuration rewrites, the four rows of contracts/names.md (a Google Cloud runtime's `type:`; a qualified instance or storage word; a qualified state backend word; the key of a tree's own image-source block); that the system's line naming the `gcloud` extra for `type: gcloud` is not to be followed, since it installs the former distributions beside the new ones (write `gcp`); and that the former and the new distributions are not installed together (remove the former first, or install the system without its `gcloud` extra). Said once, here; the package READMEs link it

**Checkpoint**: the former words are refused and the reader is told
what to write.

---

## Phase 5: User Story 3 - A release still publishes (Priority: P3)

**Goal**: on the branch, the release command takes a development
version written out, and the release document says the order for names
new to the index. The release itself is Phase 7, after the merge.

**Independent Test**: `just release 0.2.4.dev1 test yes` says its plan
and changes nothing; after the merge, `just published 0.2.4` (Phase 7).

- [X] T032 [US3] Write first, in `tests/tooling/test_release_refuses_a_held_version.py`, the release command's two cases (plan D4; contracts/first-release.md, "What `just release` accepts"). One: a development version written out is taken (`release.new_version("0.2.4.dev1")` gives it back; the dry form with it, the indexes stubbed as holding nothing, exits 0 and its plan carries `0.2.4.dev1` and `v0.2.4.dev1`), and a word of neither form (`0.2.4.dev`, `0.2.4dev1`, `0.2.4.rc1`) is refused with nothing changed. Two: the bump configuration, run for real on a scratch copy of the four manifests, writes `0.2.4.dev1` into each version and into the OpenTofu plugin's exact pin on the runtime, then `0.2.4` from it, and a part still gives a final (`patch` from `0.2.4` is `0.2.5`). Run it: record that it fails
- [X] T033 [US3] Make T032 pass: in `scripts/release`, a version written out may be `X.Y.Z.devN` (`VERSION`, the refusal's example, the docstring); in the root `pyproject.toml`, `[tool.bumpversion]` parses and writes both forms; in the `Justfile`, the `release` comment says a development version is taken only when written out. A part (`major`, `minor`, `patch`) still gives a final; `.github/workflows/publish.yml` compares the tag with the manifest's version as text and needs no change (research R8)
- [X] T034 [US3] In `specs/002-rename-repository/quickstart.md`, boxes 6, 11 and 14 become v2: each `just release ...` is run as `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release ...`, with a line under each box saying why (plan D3: with an upload token in the environment `scripts/release` uploads its local build before the tag, the alternative the plan refused; the operator's shell holds `TEST_PYPI_TOKEN`). No other box changes
- [X] T035 [P] [US3] `docs/RELEASING.md` (FR-011): the projects' and the repository's names throughout, the fork section's among them (its namespaces, `gcp-runtime/gcp`, the path `packages/gcp-tofu-plugin/pyproject.toml`; what cs-image-system's extra is still called is linked from the README, not restated); "A project new to the index" says the order of contracts/first-release.md for names the index has never held: the development version tagged and pushed with no upload token in the environment, its `Publish` run failing at the exchange as expected, the run's own build uploaded with a token typed for that upload, each project given its trusted publisher, the failed job rerun, `just published`, then the release; `just release X.Y.Z.devN` is named as a development version written out; the correction of 2026-12-04 keeps its words as history
- [X] T036 [US3] Checkpoint: T032's tests pass; `just lint` and `just typecheck` (0 errors); `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4.dev1 test yes; git status --short` (quickstart box 6, about 1 minute) says `0.2.3 -> 0.2.4.dev1: free on both indexes, untagged; published by the tag's push`, then `dry`, and changes nothing (the status lists what it listed before the command)

**Checkpoint**: the tree can cut the development version the first
release needs; nothing has been released.

---

## Phase 6: Polish, the proofs on the branch, and the merge

- [X] T037 Run `just test` to a log: none skipped, the type check at 0 errors, the golden unmoved; measure the Budget's right side as T003 measured the left, and write the plan's "Actual" in `specs/002-rename-repository/plan.md` with a reason for any figure outside its range (expected: the sources within 5 lines of 3,161; `scripts/` +5 to +15; the `Justfile` within 3 lines of 137; test lines +40 to +90; tests collected +4 to +7; 48 golden files, none moved)
- [X] T038 Walk `specs/002-rename-repository/quickstart.md` boxes 1 to 7 as written and record each box's result: for box 5, the count of lines of each allowed kind (Google's command-line tool; a record of history; what cs-image-system's extra is still called; a former word written to be refused or rewritten) and zero of no kind; for box 7 (`just full-test`), the time it took. Boxes 2 and 6 read a committed tree: the commit is the operator's word, and on an uncommitted tree their status lines list this work's files and are recorded so
- [X] T039 Run `/speckit-converge 002-rename-repository` by an independent reader (read-only; each finding put to a refuter; the checksum of `specs/002-rename-repository/tasks.md` recorded before any append); complete any task it appends and record what it found; set row 2's **Converged** mark and **Last converge check** in `specs/README.md` from the result
- [X] T040 Bring the specification's own files up to date: the status line of `specs/002-rename-repository/spec.md` and row 2 of `specs/README.md` (implemented, the task count, the date)
- [X] T041 **MERGE (the operator's word)**, step 1 of contracts/first-release.md: commit and push the branch; once its CI passes, squash-merge it into `develop` with git-flow (`--squash --keep --push`), the message the outcome, `---`, the plan verbatim; `git diff develop feature/002-rename-repository` is empty; the branch is kept on origin; `develop`'s CI passes on the merge and no `Publish` run started (no tag was pushed). Record the commits and the runs in `specs/002-rename-repository/tasks.md`

**Checkpoint**: a stop is possible here with nothing half done: the
merged tree builds, tests, passes CI and publishes nothing.

---

## Phase 7: After the merge, the operator's order

**Purpose**: steps 2 to 10 of contracts/first-release.md, in that
order and no other. Each is a quickstart box.

- [X] T042 [US1] **THE OPERATOR'S**, quickstart box 8 (FR-001, SC-001), right after T041: the repository is renamed on GitHub to `infrastructurebuilder/cs-image-system-gcp-plugin`, and this checkout's `origin` is set to the new address. Record in `specs/002-rename-repository/tasks.md` the two `full_name` answers (the new address, and the former through its redirect) and, read-only, that the default branch, the environments `pypi` and `testpypi` and the two secrets' names are as research R9 read them
- [X] T043 **THE OPERATOR'S**, quickstart box 9 (FR-013), due right after T042 and before T044: the federation provider's condition names `infrastructurebuilder/cs-image-system-gcp-plugin` in place of the former address, and the read-only service account gains the member for the new name and loses the former's; the reference's entry is untouched in both. Record in `specs/002-rename-repository/tasks.md` what the condition and the members name after the change, with no project number
- [X] T044 On the operator's word, quickstart box 10 (FR-013, SC-006): one dispatched `live` run on the renamed repository's `develop`. Record in `specs/002-rename-repository/tasks.md` its id and that, under `live`, "Federated Google Cloud credentials" and "Live tests" succeeded and no step was skipped; the run reads Google Cloud and creates nothing, and the record says that nothing billable was left standing
- [X] T045 [US3] **RELEASE (the operator's word)**, quickstart box 11 (FR-011; step 5): from a clean `develop`, `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4.dev1` (its plan line must say "published by the tag's push" before anything else is read), then `git push origin HEAD v0.2.4.dev1`. Record in `specs/002-rename-repository/tasks.md` the commit, the tag, the `Publish` run's id and its two verdicts, `success  build` and `failure  testpypi`: the failure is the index refusing a repository no project names yet, with nothing uploaded. Any other failure stops the order here
- [X] T046 [US3] **THE OPERATOR'S**, quickstart box 12 (steps 6 and 7): that run's own `dist` artifact is uploaded to TestPyPI with a token typed at the prompt (in no file, no history and no secret, and unset by the line that used it), which creates the three projects; then, in the browser, each project is given its trusted publisher: owner `infrastructurebuilder`, repository `cs-image-system-gcp-plugin`, workflow `publish.yml`, environment `testpypi`. Record in `specs/002-rename-repository/tasks.md` the `200` for each of the three names and that each names its publisher. If the index refuses to create one (its daily limit on new projects), the others stay and this task is finished on a later day, before T047
- [X] T047 [US3] On the operator's word, quickstart box 13 (steps 8 and 9): the run's failed job is rerun and passes, finding every file already there, and `just published 0.2.4.dev1` says the three are published and installable. Record in `specs/002-rename-repository/tasks.md` the run's verdict (`success  testpypi`) and that line. A rerun refused with `403 ... OIDC scoped token is not valid for project` met the index's lag: it is run again a minute later
- [X] T048 [US3] **RELEASE (the operator's word)**, quickstart box 14 (FR-011, FR-012, SC-004; step 10), not before T047's run is green for all three: `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4`, `git push origin HEAD v0.2.4`, the `Publish` run, then `just published 0.2.4`. Record in `specs/002-rename-repository/tasks.md` the commit, the tag, the run's id with `success  Publish to TestPyPI` under `testpypi` and no token anywhere, and `published: 0.2.4 is published and installable`; every run the release started is green

**Checkpoint**: the family is `gcp` at its address and on the index.

---

## Phase 8: After the release

- [X] T049 Walk quickstart box 15 (SC-003; User Story 1, scenario 3; User Story 2, scenario 3) and record in `specs/002-rename-repository/tasks.md`: `new words: exit 0` for the fixture beside the system's release installed without its `gcloud` extra; for the copy written `type: gcloud`, the count of lines naming `cs-image-system[gcloud]` (1 or more, until cs-image-system's own change) and `0` files generated
- [X] T050 Walk quickstart box 16 (research R5) and copy into the records of `specs/002-rename-repository/tasks.md` the system's own lines for both sets in one environment; if they show the warning in `README.md` (T031) is not exact, correct it and say so in the record
- [X] T051 Record in `specs/002-rename-repository/tasks.md` what this release leaves to others, changing none of them (FR-008, FR-010, FR-012; the plan's "Elsewhere"): read-only, the three former projects' newest version on TestPyPI is still 0.2.3, and the three `gcp` projects' descriptions at 0.2.4 hold no link into `cs-image-system-3/blob/develop/packages/aws-`; name the changes still owed, each that repository's own specification (cs-image-system's `gcp` extra, its table of words and the line for `type: gcloud`, its starters, documents and links; the reference's `type: gcp`; the AWS family's links into `packages/gcloud-*`; cs-image-system-azure-plugin's type-check path); and give the operator, for T085 of cs-image-system's specification 007, the release's version and its `Publish` run
- [X] T052 Mark specification 002 **complete** in the status line of `specs/002-rename-repository/spec.md` and row 2 of `specs/README.md` (the date; **Released in** 0.2.4) once the six conditions of the constitution's definition of done hold: every task checked and recorded; the converge run's tasks done; quickstart boxes 1 to 16 walked and recorded; the squash-merge, the branch kept; 0.2.4.dev1 and 0.2.4 published with every run they started green, the development version's rerun among them; and this line

---

## Dependencies & Execution Order

- **Phase 1**, then **Phase 2** (the tests, seen to fail) blocks every
  story.
- **US1** (Phase 3): T007 first. T008 to T019 follow it, in any order.
  T020 needs all of them; then T021, then T022. T023 to T028 may be
  written beside T008 to T019, but T024 needs T012's catalog key. T029
  is last.
- **US2** (Phase 4) needs Phase 3: its refusals pass only once the
  names moved, and T031 edits the section of `README.md` that T023
  wrote.
- **US3** on the branch (Phase 5) follows Phase 3, since T015 and T019
  edit the same files (`scripts/release`,
  `tests/tooling/test_release_refuses_a_held_version.py`); T035 may be
  written any time after T007.
- **Phase 6** follows the stories; T041 is the operator's word.
- **Phase 7** is strictly in order, T042 to T048
  (contracts/first-release.md): the rename, the two access changes, the
  `live` run, the development version, its upload and the publishers,
  the rerun, the release. T048 does not start until T047's run is green
  for all three projects.
- **Phase 8** follows T048; T052 is last.

## Parallel Opportunities

- T008 to T019: twelve tasks in different files, once T007 has moved
  the directories.
- T023 to T028: six documents, each its own file.
- T035 beside T032 to T034.

## Parallel Example: User Story 1

```text
After T007 (the moves), together:
  T008 packages/gcp-runtime-plugin/pyproject.toml
  T009 packages/gcp-tofu-plugin/pyproject.toml
  T010 packages/gcp-state-plugin/pyproject.toml
  T011 pyproject.toml
  T012 the runtime package's sources
  T013 the OpenTofu package's sources
  T014 the state package's sources
  T015 Justfile, scripts/release, scripts/full-test-legs
  T016 .github/workflows/publish.yml
  T017 the packages' own tests
  T018 tests/pipeline
  T019 tests/tooling
Then, in turn: T020 (just lock, just init), T021, T022.
```

## Implementation Strategy

- **MVP**: Phases 1 to 3. The tree is `gcp`, the acceptance tests pass
  and the golden did not move. Nothing outside the branch has changed.
- Then the refusals' document (Phase 4), the release command and the
  release document (Phase 5), the proofs, convergence and the merge
  (Phase 6).
- After the merge, the operator's order (Phase 7), one box at a time,
  each recorded before the next. A stop is possible after T041 with
  nothing half done; between T042 and T043 only the `live` job, which
  runs when dispatched, cannot sign in.
- Last, the two observations from the index and the closing records
  (Phase 8).

---

## Phase 9: Convergence

- [X] T053 Refuse a development version numbered 0 in `scripts/release` (`0.2.4.dev0`): the bump configuration writes it as the final `0.2.4` while the command would probe and tag `v0.2.4.dev0`; write the case first in `tests/tooling/test_release_refuses_a_held_version.py` and see it fail, per plan D4 and contracts/first-release.md, "What `just release` accepts" (partial)
- [X] T054 Replace the working rule's "`just full-test` is not yet measured on this tree" in `specs/002-rename-repository/tasks.md` with the time T038 measured, per Constitution X (contradicts)
