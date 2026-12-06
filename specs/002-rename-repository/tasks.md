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
- Times: `just test` takes about 2 minutes; `just full-test` is not yet
  measured on this tree.
- Records written after the merge (Phases 7 and 8) are made on the kept
  branch after it takes `develop`, and reach `develop` on the operator's
  word.

## Records

Filled in as tasks complete.

| Task | Record |
| --- | --- |

---

## Phase 1: Setup

- [ ] T001 Confirm the checkout is on `feature/002-rename-repository`, holds `develop`'s `d3b2c57`, and has no change but `specs/002-rename-repository/tasks.md` and `specs/README.md`; record the start commit
- [ ] T002 Run `just test` before any change and record its result (the baseline: 211 tests, none skipped, the type check at 0 errors)
- [ ] T003 Measure the left side of the Budget in `specs/002-rename-repository/plan.md` and record each figure beside the plan's: the 19 `.py` files under `packages/*/src` (3,161 lines: `git ls-files 'packages/*/src/**/*.py' | xargs cat | wc -l`), `scripts/` (463), the `Justfile` (137), the test lines (5,199: `git ls-files 'tests/**/*.py' 'tests/*.py' 'packages/*/tests/*.py' | xargs cat | wc -l`), the tests collected (211), the golden's files (48) and its tree id (`git rev-parse e42b11b:tests/golden`, expected `9d8c8acf69933516b977dedaf93f9982beb7a409`); a figure that differs from the plan's is recorded with the difference

---

## Phase 2: Foundational (the tests, first)

**Purpose**: the new words and the refusals written as tests before any
name moves, and seen to fail (the plan's Delivery order, step 2). T005
is User Story 2's proof; it sits here because it must be seen to fail
on the unrenamed tree.

- [ ] T004 Write the new forms first: in `tests/fixture/cfg/runtime-builders.yml` the runtime's `type: gcloud` (line 8) becomes `type: gcp` (its name `gcloud-east1` and its aliases stay); in `tests/pipeline/test_qualified_words.py` the `QUALIFIED` rows become `gcp-runtime/gcp`, `gcp-tofu/tofu-gce`, `gcp-tofu/tf-gcp-pd` and `gcp-state/gcs`, and the four module assertions become `cs_image_system.gcp_runtime`, `cs_image_system.gcp_tofu_plugin` (twice) and `cs_image_system.gcp_state_plugin`; in `tests/pipeline/test_golden.py` (lines 29 and 30) the families become `gcp_runtime`, `gcp_tofu_plugin` and `gcp_state_plugin`
- [ ] T005 Write the refusals first (User Story 2; FR-005, research R4, plan D6), in `tests/pipeline/test_qualified_words.py`: the `FORMER` rows become four, each a word in a former namespace with the installed form and the bare word its refusal carries: `gcloud-tofu/tofu-gce` (`gcp-tofu/tofu-gce`, `tofu-gce`), `gcloud-tofu/tf-gcp-pd` on the storage builder `gcp-pd` (`gcp-tofu/tf-gcp-pd`, `tf-gcp-pd`), `gcloud-state/gcs` (`gcp-state/gcs`, `gcs`) and `gcloud-runtime/gcp` on the runtime `gcloud-east1` (`gcp-runtime/gcp`, `gcp`); the two older rows (`tf-gcp/tofu-gce`, `gcs-state/gcs`) are removed; one new test, with the two cases `gcloud` and `gcloud-runtime/gcloud` written as the runtime's `type:`, asserts that the load is refused by an `UnknownTypeError` that is not an `UnknownPrefixError`, that its `word` is the word as written and its `registered` holds `gcp`, and that nothing was generated under the copied configuration; the module's docstring names the `gcp` namespaces and the former ones as refused; no assertion reads the refusal's sentence
- [ ] T006 Run `just pytest tests/pipeline/test_qualified_words.py tests/pipeline/test_golden.py -q` on the unrenamed tree and record that it fails, with the counts and the reason (no installed plugin registers `gcp` yet); nothing else is run until Phase 3 has moved the names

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

- [ ] T007 [US1] Move the three directories and the three import packages with `git mv`, so their history follows, changing no file's own name: `packages/gcloud-runtime-plugin` to `packages/gcp-runtime-plugin` and, inside it, `src/cs_image_system/gcloud_runtime` to `src/cs_image_system/gcp_runtime`; `packages/gcloud-tofu-plugin` to `packages/gcp-tofu-plugin` and `src/cs_image_system/gcloud_tofu_plugin` to `src/cs_image_system/gcp_tofu_plugin`; `packages/gcloud-state-plugin` to `packages/gcp-state-plugin` and `src/cs_image_system/gcloud_state_plugin` to `src/cs_image_system/gcp_state_plugin`; `git status --short` shows the renames
- [ ] T008 [P] [US1] In `packages/gcp-runtime-plugin/pyproject.toml`: the name `cs-image-system-gcp-runtime-plugin`; the description says the `gcp` runtime type; `Repository` and `Package README` name `infrastructurebuilder/cs-image-system-gcp-plugin` and `packages/gcp-runtime-plugin/README.md`; the entry points of contracts/names.md: under `cs_image_system.plugins.runtime`, `gcp = "cs_image_system.gcp_runtime.main:initialize"` (was `gcloud`); under `cs_image_system.bootstrap`, `gcp = "cs_image_system.gcp_runtime.bootstrap:gcp_section"` (its name unchanged); under `cs_image_system.modules`, `modules = "cs_image_system.gcp_runtime:tfmodules"`; the version stays 0.2.3
- [ ] T009 [P] [US1] In `packages/gcp-tofu-plugin/pyproject.toml`: the name `cs-image-system-gcp-tofu-plugin`; the exact pin `cs-image-system-gcp-runtime-plugin==0.2.3`; the two URLs; under `cs_image_system.plugins.instance`, `gcp-tofu-plugin = "cs_image_system.gcp_tofu_plugin.main:initialize"` (was `gcloud-tofu-plugin`)
- [ ] T010 [P] [US1] In `packages/gcp-state-plugin/pyproject.toml`: the name `cs-image-system-gcp-state-plugin`; the two URLs; under `cs_image_system.plugins.state`, `gcp_state_plugin = "cs_image_system.gcp_state_plugin.main:initialize"` (was `gcloud_state_plugin`)
- [ ] T011 [P] [US1] In the root `pyproject.toml`: the name `cs-image-system-gcp-plugin-workspace`; the three names in the `dev` group and in `[tool.uv.sources]`; the bump configuration's third file entry (`packages/gcp-tofu-plugin/pyproject.toml`, searching for and writing `"cs-image-system-gcp-runtime-plugin==<version>"`); the three `testpaths` and the three pyright `extraPaths`; the opening comment no longer says how an operator installs (it named `cs-image-system[gcloud]`) and points at the README's install section; the version stays 0.2.3 and no floor moves
- [ ] T012 [P] [US1] In `packages/gcp-runtime-plugin/src/cs_image_system/gcp_runtime/`: the runtime's registered word is `gcp` (`GCP_RUNTIME` in `gcp_runtime_builders.py`, `GCP` in `gcp_runtime_models.py`); `image_source_package` is `cs_image_system.gcp_runtime`; the provider-specific image registers under `gcp` (`gcp_provider_specific_image.py`); the bootstrap section's three reads of a tree's runtime by its type ask for `gcp` (`bootstrap.py`: `runtime_of_type` twice, the comparison with a runtime's `type` once); the test support finds a fixture's runtimes by the type `gcp` (`testing.py`, three places); the five `gcloud:` keys of `data/image-sources.yml` become `gcp:`; every import, docstring and comment names `cs_image_system.gcp_runtime`. What names Google's command-line tool stays: `facts.probe(["gcloud", ...])`, `executable: str | None = "gcloud"`, `get_executable() or "gcloud"`, `gcloud_binary`, and `~/.config/gcloud` in `session.py`
- [ ] T013 [P] [US1] In `packages/gcp-tofu-plugin/src/cs_image_system/gcp_tofu_plugin/`: the imports of `cs_image_system.gcp_runtime` in `tf_gce_instance_builder.py` and `tf_gcp_storage_builder.py`, and every docstring or comment that names a package or the runtime's word; `_gcloud()` and the `"gcloud"` it returns name the command-line tool and stay
- [ ] T014 [P] [US1] In `packages/gcp-state-plugin/src/cs_image_system/gcp_state_plugin/gcs_state_builder.py`: the state plugin's copy of the runtime's word becomes `GCP_RUNTIME_TYPE = "gcp"` (was `GCLOUD_RUNTIME_TYPE = "gcloud"`), in its three uses; the docstrings and comments of the package's four files name the `gcp` packages
- [ ] T015 [P] [US1] In the `Justfile`: `packages := "gcp-runtime-plugin gcp-tofu-plugin gcp-state-plugin"`, and the `full-test` comment says the one leg `scripts/full-test-legs` holds (the low end of the SDK ranges), not two starter legs it does not hold; in `scripts/release`: `NAMES` and the docstring; in `scripts/full-test-legs`: `PACKAGES`
- [ ] T016 [P] [US1] In `.github/workflows/publish.yml`: the `build` job's condition names `infrastructurebuilder/cs-image-system-gcp-plugin`, and the step "The tag is the family's version" reads `packages/gcp-runtime-plugin/pyproject.toml`; `.github/workflows/ci.yml` names only Google's command-line tool and is unchanged
- [ ] T017 [P] [US1] In the packages' own tests (`packages/gcp-runtime-plugin/tests/test_gcp_provider_specific_image.py`, `test_gcp_utils.py` and `test_keeps_to_the_surface.py`; `packages/gcp-tofu-plugin/tests/test_keeps_to_the_surface.py` and `test_storage_variables.py`; `packages/gcp-state-plugin/tests/test_gcs_backend.py` and `test_keeps_to_the_surface.py`): the imports, the package path each surface check holds, the name the provider-specific image registers under (`gcp`), and the docstrings
- [ ] T018 [P] [US1] In the 21 files of `tests/pipeline/` beside Phase 2's two (`family.py`, `test_aws_parity_gce.py`, `test_bake_user_gce.py`, `test_bootstrap_gcp.py`, `test_configuration_ownership_gce.py`, `test_docs_image_sources_gce.py`, `test_ephemeral_gce.py`, `test_gce_cycle.py`, `test_gcp_runtime.py`, `test_image_sources_gce.py`, `test_leaves_the_process_alone.py`, `test_mount_verification.py`, `test_names_gce.py`, `test_os_types_gce.py`, `test_power_state_gce.py`, `test_preflight_gce.py`, `test_public_safe_gce.py`, `test_registration_namespaces_gce.py`, `test_state_query_gce.py`, `test_vendor_images_gce.py`, `test_version_checks_gce.py`): the imports of the three import packages; the namespaces (`gcp-runtime`, `gcp-tofu`, `gcp-state`); the paths under `packages/gcp-runtime-plugin`; an image-source block's key (`gcp:`); the runtime's type word where a test writes or reads it (in `test_preflight_gce.py`, lines 33, 39 and 55, read each); the test names and docstrings that name a package. `gcloud-east1` stays, and so does every `gcloud` that is the command-line tool (the probes in `test_bootstrap_gcp.py`)
- [ ] T019 [P] [US1] In `tests/tooling/`: `test_installable.py` (the family's three names near line 33; the scratch manifest's and the scratch lock's names and editable path near lines 214, 280 and 282), `test_publish_commands_parse.py` (the stand-in wheel's name) and `test_release_refuses_a_held_version.py` (the three names) say the `gcp` distributions
- [ ] T020 [US1] Run `just lock`, then `just init` (each waits 10 minutes at most, usually under one), so the environment loses the former editable installs before anything runs: both namespaces installed at once is research R5's collision. Check that `uv pip list 2>/dev/null | grep -c 'cs-image-system-gcloud'` prints `0` (read the number: the status is 1 on `0`) and that `git diff uv.lock` moves the family's names alone and no version of the system
- [ ] T021 [US1] Checkpoint, the golden (FR-006): `just lint` and `just typecheck` (0 errors); `just pytest tests/pipeline/test_qualified_words.py tests/pipeline/test_golden.py -q` passes (quickstart box 3); `git diff --stat e42b11b -- tests/golden; git diff --quiet e42b11b -- tests/golden && echo "golden: unmoved"` prints `golden: unmoved` alone (box 2). A file listed is read whole and explained in the records before anything else goes on
- [ ] T022 [US1] The starter copy (plan D5, research R6): first run `just pytest tests/pipeline/test_bootstrap_gcp.py tests/pipeline/test_bootstrap_coverage_gce.py -q` and record that the tests reading the installed system's `standard-gce` starter fail (it writes `type: gcloud`); then, in `tests/pipeline/starter_support.py`, `_starter_copy` rewrites `type: gcloud` to `type: gcp` in its copy's `cfg/runtime-builders.yml` alone, only where the installed starter still writes the former word, and its docstring says when the rewrite goes (when the floor on the system reaches the release whose starters write `gcp`); the bootstrap section itself reads no runtime written `type: gcloud` (plan D2); the two files pass

### The documents

- [ ] T023 [P] [US1] `README.md`: the title `cs-image-system-gcp-plugin`; the family's table (the three distributions, their import packages, the `gcp` runtime type, the entry points `gcp`, `gcp-tofu-plugin` and `gcp_state_plugin`, the links to `packages/gcp-*-plugin/README.md`); the namespaces (`gcp-runtime`, `gcp-tofu`, `gcp-state`) and their qualified examples; the record "Renamed on 2026-12-04, from release 0.2.3" keeps its words as history and is followed by this rename's own record (from 0.2.4: the three distributions, import packages and namespaces and the runtime's word, each former and new); "Installing" says what is true at 0.2.4 (FR-009): the three `gcp` distributions installed by name beside a release of the system installed without its `gcloud` extra, in the form quickstart box 15 proves, and that cs-image-system's extra names them from its own later release and is called `gcloud` until then (it installs the former distributions, at 0.2.3)
- [ ] T024 [P] [US1] `packages/gcp-runtime-plugin/README.md`: the names throughout (the distribution, the import package, the namespace, `type: gcp` at the three places it writes a runtime's type, and the image-source table's key, which `tests/pipeline/test_docs_image_sources_gce.py` holds to the catalog); its install lines become a link to the README's install section at the new address (plan D7); the link to `aws-runtime-plugin` (near line 1260) points at `https://github.com/infrastructurebuilder/cs-image-system-aws/blob/develop/packages/aws-runtime-plugin/README.md` (cs-image-system's specification 007, T085); every `gcloud` that is the command-line tool stays
- [ ] T025 [P] [US1] `packages/gcp-tofu-plugin/README.md`: the names throughout (`type: gcp` at the four places it writes a runtime's type; the qualified words); its install lines become the same link (plan D7); the three links into cs-image-system-3's AWS packages (near lines 17, 1205 and 1208) point at `https://github.com/infrastructurebuilder/cs-image-system-aws/blob/develop/packages/aws-tofu-ebs-instance-plugin/README.md` (twice) and `.../packages/aws-state-plugin/README.md` (T085); every `gcloud` that is the command-line tool stays
- [ ] T026 [P] [US1] `packages/gcp-state-plugin/README.md`: the names throughout; its install lines become the same link (plan D7); the link to `aws-state-plugin` (near line 462) points at `https://github.com/infrastructurebuilder/cs-image-system-aws/blob/develop/packages/aws-state-plugin/README.md` (T085)
- [ ] T027 [P] [US1] `docs/CONFIGURATION.md`: the runtime's type word (`type: gcp`), the qualified words (`gcp-runtime/gcp`, `gcp-tofu/<word>`, `gcp-state/gcs`) and the image-source key (`gcp:`); the `gcloud` executable stays
- [ ] T028 [P] [US1] `.specify/memory/constitution.md`, the wording amendment 1.0.1 the operator approved (spec, Clarifications, 2026-12-06; FR-009, plan D9): the title becomes `# cs-image-system-gcp-plugin Constitution`; the version line says `1.0.1`, with the day the amendment is made as **Last Amended**; the record of amendments (the comment at the top) gains one entry naming the version change `1.0.0 -> 1.0.1`, the former title and the operator's approval of 2026-12-06; no principle and no other sentence changes (`git diff` shows the title, the version line and the record alone)
- [ ] T029 [US1] Checkpoint: `just test` passes whole, none skipped, the type check at 0 errors (quickstart box 1, about 2 minutes); the golden is still unmoved (box 2); the strict search of box 4 lists only `README.md`, `docs/RELEASING.md` (its names wait for Phase 5; its correction of 2026-12-04 stays after it), `.specify/memory/constitution.md`, `tests/pipeline/test_qualified_words.py` and `tests/pipeline/starter_support.py`. Any other file is a statement left behind, corrected before the phase ends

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

- [ ] T030 [US2] Checkpoint, the refusals (FR-005, plan D2): `just pytest tests/pipeline/test_qualified_words.py -q` passes with T005's cases (the four former-namespace rows and the two former runtime words); record that nothing in the family answers a former word: `git grep -n 'gcloud' -- 'packages/*/pyproject.toml'` prints nothing, and no registration under `packages/*/src` names `gcloud` but as the command-line tool
- [ ] T031 [US2] `README.md`, "Installing" (FR-009; User Story 2, scenario 3): the table of what a configuration rewrites, the four rows of contracts/names.md (a Google Cloud runtime's `type:`; a qualified instance or storage word; a qualified state backend word; the key of a tree's own image-source block); that the system's line naming the `gcloud` extra for `type: gcloud` is not to be followed, since it installs the former distributions beside the new ones (write `gcp`); and that the former and the new distributions are not installed together (remove the former first, or install the system without its `gcloud` extra). Said once, here; the package READMEs link it

**Checkpoint**: the former words are refused and the reader is told
what to write.

---

## Phase 5: User Story 3 - A release still publishes (Priority: P3)

**Goal**: on the branch, the release command takes a development
version written out, and the release document says the order for names
new to the index. The release itself is Phase 7, after the merge.

**Independent Test**: `just release 0.2.4.dev1 test yes` says its plan
and changes nothing; after the merge, `just published 0.2.4` (Phase 7).

- [ ] T032 [US3] Write first, in `tests/tooling/test_release_refuses_a_held_version.py`, the release command's two cases (plan D4; contracts/first-release.md, "What `just release` accepts"). One: a development version written out is taken (`release.new_version("0.2.4.dev1")` gives it back; the dry form with it, the indexes stubbed as holding nothing, exits 0 and its plan carries `0.2.4.dev1` and `v0.2.4.dev1`), and a word of neither form (`0.2.4.dev`, `0.2.4dev1`, `0.2.4.rc1`) is refused with nothing changed. Two: the bump configuration, run for real on a scratch copy of the four manifests, writes `0.2.4.dev1` into each version and into the OpenTofu plugin's exact pin on the runtime, then `0.2.4` from it, and a part still gives a final (`patch` from `0.2.4` is `0.2.5`). Run it: record that it fails
- [ ] T033 [US3] Make T032 pass: in `scripts/release`, a version written out may be `X.Y.Z.devN` (`VERSION`, the refusal's example, the docstring); in the root `pyproject.toml`, `[tool.bumpversion]` parses and writes both forms; in the `Justfile`, the `release` comment says a development version is taken only when written out. A part (`major`, `minor`, `patch`) still gives a final; `.github/workflows/publish.yml` compares the tag with the manifest's version as text and needs no change (research R8)
- [ ] T034 [US3] In `specs/002-rename-repository/quickstart.md`, boxes 6, 11 and 14 become v2: each `just release ...` is run as `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release ...`, with a line under each box saying why (plan D3: with an upload token in the environment `scripts/release` uploads its local build before the tag, the alternative the plan refused; the operator's shell holds `TEST_PYPI_TOKEN`). No other box changes
- [ ] T035 [P] [US3] `docs/RELEASING.md` (FR-011): the projects' and the repository's names throughout, the fork section's among them (its namespaces, `gcp-runtime/gcp`, the path `packages/gcp-tofu-plugin/pyproject.toml`; what cs-image-system's extra is still called is linked from the README, not restated); "A project new to the index" says the order of contracts/first-release.md for names the index has never held: the development version tagged and pushed with no upload token in the environment, its `Publish` run failing at the exchange as expected, the run's own build uploaded with a token typed for that upload, each project given its trusted publisher, the failed job rerun, `just published`, then the release; `just release X.Y.Z.devN` is named as a development version written out; the correction of 2026-12-04 keeps its words as history
- [ ] T036 [US3] Checkpoint: T032's tests pass; `just lint` and `just typecheck` (0 errors); `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4.dev1 test yes; git status --short` (quickstart box 6, about 1 minute) says `0.2.3 -> 0.2.4.dev1: free on both indexes, untagged; published by the tag's push`, then `dry`, and changes nothing (the status lists what it listed before the command)

**Checkpoint**: the tree can cut the development version the first
release needs; nothing has been released.

---

## Phase 6: Polish, the proofs on the branch, and the merge

- [ ] T037 Run `just test` to a log: none skipped, the type check at 0 errors, the golden unmoved; measure the Budget's right side as T003 measured the left, and write the plan's "Actual" in `specs/002-rename-repository/plan.md` with a reason for any figure outside its range (expected: the sources within 5 lines of 3,161; `scripts/` +5 to +15; the `Justfile` within 3 lines of 137; test lines +40 to +90; tests collected +4 to +7; 48 golden files, none moved)
- [ ] T038 Walk `specs/002-rename-repository/quickstart.md` boxes 1 to 7 as written and record each box's result: for box 5, the count of lines of each allowed kind (Google's command-line tool; a record of history; what cs-image-system's extra is still called; a former word written to be refused or rewritten) and zero of no kind; for box 7 (`just full-test`), the time it took. Boxes 2 and 6 read a committed tree: the commit is the operator's word, and on an uncommitted tree their status lines list this work's files and are recorded so
- [ ] T039 Run `/speckit-converge 002-rename-repository` by an independent reader (read-only; each finding put to a refuter; the checksum of `specs/002-rename-repository/tasks.md` recorded before any append); complete any task it appends and record what it found; set row 2's **Converged** mark and **Last converge check** in `specs/README.md` from the result
- [ ] T040 Bring the specification's own files up to date: the status line of `specs/002-rename-repository/spec.md` and row 2 of `specs/README.md` (implemented, the task count, the date)
- [ ] T041 **MERGE (the operator's word)**, step 1 of contracts/first-release.md: commit and push the branch; once its CI passes, squash-merge it into `develop` with git-flow (`--squash --keep --push`), the message the outcome, `---`, the plan verbatim; `git diff develop feature/002-rename-repository` is empty; the branch is kept on origin; `develop`'s CI passes on the merge and no `Publish` run started (no tag was pushed). Record the commits and the runs in `specs/002-rename-repository/tasks.md`

**Checkpoint**: a stop is possible here with nothing half done: the
merged tree builds, tests, passes CI and publishes nothing.

---

## Phase 7: After the merge, the operator's order

**Purpose**: steps 2 to 10 of contracts/first-release.md, in that
order and no other. Each is a quickstart box.

- [ ] T042 [US1] **THE OPERATOR'S**, quickstart box 8 (FR-001, SC-001), right after T041: the repository is renamed on GitHub to `infrastructurebuilder/cs-image-system-gcp-plugin`, and this checkout's `origin` is set to the new address. Record in `specs/002-rename-repository/tasks.md` the two `full_name` answers (the new address, and the former through its redirect) and, read-only, that the default branch, the environments `pypi` and `testpypi` and the two secrets' names are as research R9 read them
- [ ] T043 **THE OPERATOR'S**, quickstart box 9 (FR-013), due right after T042 and before T044: the federation provider's condition names `infrastructurebuilder/cs-image-system-gcp-plugin` in place of the former address, and the read-only service account gains the member for the new name and loses the former's; the reference's entry is untouched in both. Record in `specs/002-rename-repository/tasks.md` what the condition and the members name after the change, with no project number
- [ ] T044 On the operator's word, quickstart box 10 (FR-013, SC-006): one dispatched `live` run on the renamed repository's `develop`. Record in `specs/002-rename-repository/tasks.md` its id and that, under `live`, "Federated Google Cloud credentials" and "Live tests" succeeded and no step was skipped; the run reads Google Cloud and creates nothing, and the record says that nothing billable was left standing
- [ ] T045 [US3] **RELEASE (the operator's word)**, quickstart box 11 (FR-011; step 5): from a clean `develop`, `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4.dev1` (its plan line must say "published by the tag's push" before anything else is read), then `git push origin HEAD v0.2.4.dev1`. Record in `specs/002-rename-repository/tasks.md` the commit, the tag, the `Publish` run's id and its two verdicts, `success  build` and `failure  testpypi`: the failure is the index refusing a repository no project names yet, with nothing uploaded. Any other failure stops the order here
- [ ] T046 [US3] **THE OPERATOR'S**, quickstart box 12 (steps 6 and 7): that run's own `dist` artifact is uploaded to TestPyPI with a token typed at the prompt (in no file, no history and no secret, and unset by the line that used it), which creates the three projects; then, in the browser, each project is given its trusted publisher: owner `infrastructurebuilder`, repository `cs-image-system-gcp-plugin`, workflow `publish.yml`, environment `testpypi`. Record in `specs/002-rename-repository/tasks.md` the `200` for each of the three names and that each names its publisher. If the index refuses to create one (its daily limit on new projects), the others stay and this task is finished on a later day, before T047
- [ ] T047 [US3] On the operator's word, quickstart box 13 (steps 8 and 9): the run's failed job is rerun and passes, finding every file already there, and `just published 0.2.4.dev1` says the three are published and installable. Record in `specs/002-rename-repository/tasks.md` the run's verdict (`success  testpypi`) and that line. A rerun refused with `403 ... OIDC scoped token is not valid for project` met the index's lag: it is run again a minute later
- [ ] T048 [US3] **RELEASE (the operator's word)**, quickstart box 14 (FR-011, FR-012, SC-004; step 10), not before T047's run is green for all three: `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4`, `git push origin HEAD v0.2.4`, the `Publish` run, then `just published 0.2.4`. Record in `specs/002-rename-repository/tasks.md` the commit, the tag, the run's id with `success  Publish to TestPyPI` under `testpypi` and no token anywhere, and `published: 0.2.4 is published and installable`; every run the release started is green

**Checkpoint**: the family is `gcp` at its address and on the index.

---

## Phase 8: After the release

- [ ] T049 Walk quickstart box 15 (SC-003; User Story 1, scenario 3; User Story 2, scenario 3) and record in `specs/002-rename-repository/tasks.md`: `new words: exit 0` for the fixture beside the system's release installed without its `gcloud` extra; for the copy written `type: gcloud`, the count of lines naming `cs-image-system[gcloud]` (1 or more, until cs-image-system's own change) and `0` files generated
- [ ] T050 Walk quickstart box 16 (research R5) and copy into the records of `specs/002-rename-repository/tasks.md` the system's own lines for both sets in one environment; if they show the warning in `README.md` (T031) is not exact, correct it and say so in the record
- [ ] T051 Record in `specs/002-rename-repository/tasks.md` what this release leaves to others, changing none of them (FR-008, FR-010, FR-012; the plan's "Elsewhere"): read-only, the three former projects' newest version on TestPyPI is still 0.2.3, and the three `gcp` projects' descriptions at 0.2.4 hold no link into `cs-image-system-3/blob/develop/packages/aws-`; name the changes still owed, each that repository's own specification (cs-image-system's `gcp` extra, its table of words and the line for `type: gcloud`, its starters, documents and links; the reference's `type: gcp`; the AWS family's links into `packages/gcloud-*`; cs-image-system-azure-plugin's type-check path); and give the operator, for T085 of cs-image-system's specification 007, the release's version and its `Publish` run
- [ ] T052 Mark specification 002 **complete** in the status line of `specs/002-rename-repository/spec.md` and row 2 of `specs/README.md` (the date; **Released in** 0.2.4) once the six conditions of the constitution's definition of done hold: every task checked and recorded; the converge run's tasks done; quickstart boxes 1 to 16 walked and recorded; the squash-merge, the branch kept; 0.2.4.dev1 and 0.2.4 published with every run they started green, the development version's rerun among them; and this line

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
