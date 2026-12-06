# Implementation Plan: The Google Cloud family is named gcp: its repository, its packages and its provider word

**Branch**: `feature/002-rename-repository` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/002-rename-repository/spec.md`

## Summary

The family's provider name becomes `gcp` wherever it is written: the
three distributions, their directories and import packages, their entry
points, the runtime's type word and the key of its image-source blocks,
and every document, manifest, workflow, script and test that names them.
The namespaces follow by themselves, since the system derives them from
the distributions (research R3). The service words, Google's
command-line tool and the fixture runtime's name stay, and the golden is
expected not to move by one byte (R2).

A former word is refused by the system's own rules; the family adds
nothing to answer for it (R4). The change lands as one squash on
`develop`; then, in a fixed order, the operator renames the repository,
changes the federation's two records and dispatches one `live` run, and
the family's first release under the new names goes out: a development
version creates the three projects on the index, by the one upload made
with a token, and 0.2.4 is uploaded by the workflow with none
([contracts/first-release.md](contracts/first-release.md)).

cs-image-system's extra, its starters and its documents, and the
reference's `type: gcp`, are those repositories' own specifications
(spec, Clarifications). This plan names them and waits for none.

## Technical Context

**Language/Version**: Python 3.13 (the packages, the scripts); the
Justfile (bash); two GitHub workflows

**Primary Dependencies**: none new. The system from the index at the
lock's release (0.1.17.dev1); no floor moves

**Storage**: none. The family holds no state; its golden is 48 files

**Testing**: pytest through `just test` (211 tests collected today) and
`just full-test`; one dispatched `live` run; the `Publish` workflow's
own runs

**Target Platform**: the operator's machine and GitHub's runners; and,
changed by the operator alone, GitHub (the rename), TestPyPI (three new
projects and their publishers) and Google Cloud IAM (two records)

**Project Type**: a provider family of three plugin packages and its
release tooling

**Performance Goals**: none

**Constraints**: no behaviour changes and no emission changes; nothing
registers a former word; nothing is released under the former names;
nothing here changes access or another repository; only the third
version number moves

**Scale/Scope**: the word `gcloud` is in 78 tracked files outside
`specs/` (708 occurrences, 109 of them the fixture runtime's name,
which stays); three directories and three import packages move; 19
source files, 3,161 lines, change in names alone (research R1)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | How the plan meets it | Result |
| --- | --- | --- |
| I. Purpose first | A plugin author; operators and an adopting team; the operator who releases. Advances: none, with why (the spec) | Pass |
| II. Acceptance is executable | `just test`, `just full-test`, the golden's `git diff`, the two searches, the `Publish` runs, `just published 0.2.4`, one dispatched `live` run (quickstart, 16 boxes) | Pass |
| III. Nothing irreversible | No test, tool or job applies a root or creates anything on Google Cloud; the `live` run reads; the two access changes are the operator's own commands and create nothing | Pass |
| IV. The emission | Expected unmoved: the golden names no renamed thing (R2). A moved file is read and explained, never accepted | Pass |
| V. Public | The one token is typed at a prompt and stored nowhere; the plan names a project and a service account already named in cs-image-system's public records, and no project number | Pass |
| VI. Layers | Names only; the family still uses the SDK alone, by range, and each package's surface check still holds its own renamed package | Pass |
| VII. Budget | Below | Pass |
| VIII. One source per fact | How to install is said once, in the README; the package READMEs link it. The order for names new to the index is said once, in `docs/RELEASING.md` | Pass |
| IX. Tests guard behaviour | The new cases assert what is refused and the fields the refusal carries, never its sentence. The searches for leftover names are quickstart commands, not tests | Pass |
| X. What a change makes false | Listed below, here and elsewhere, each with whose change it is | Pass |

**Re-check after design**: still passes.

### Budget (Principle VII)

| Measure | Today | Expected | Actual (2026-12-06) | Reason for any growth |
| --- | --- | --- | --- | --- |
| Package source lines (19 files) | 3,161 | unchanged, within 5 lines | +3 (3,164) | names only, and one constant: Google's command-line tool's version checker registers under `gcloud`, the name an executable entry declares, and no longer shares the runtime word's constant (below) |
| Tooling (`scripts/`) | 463 | +5 to +15 | +6 (469), all in `scripts/release` (+5 at T037; the converge run's T053 added one) | a development version written out (D4) |
| Justfile | 137 lines | unchanged, within 3 lines | +1 (138) | the packages' names; one stale comment corrected; the `release` comment says a development version is taken only when written out |
| Test lines | 5,199 | +40 to +90 | +148 (5,347): the release command's cases +85, the qualified words +39, the starter copy +24 | the refusals (FR-005); the development version's two cases; the starter copy (D5) |
| Tests collected | 211 | +4 to +7 | +10 (221: 220 at T037; T053 added one) | the bare former word; four former-namespace rows in place of two; the release script's two cases |
| Golden files | 48 | 48, none moved | 48, none moved (tree `9d8c8acf`) | FR-006 |
| SDK surface the family uses | unchanged | unchanged | unchanged (`just surface-check` and each package's `tests/test_keeps_to_the_surface.py` pass) | no member added or dropped |

**Outside its range, and why** (Principle VII), measured on 2026-12-06
as T003 measured the left side:

- **Test lines, 58 above.** The release command's second case runs the
  real bump configuration over a scratch copy of the four manifests and
  reads back every place the number is written (the root's, each
  package's, the configuration's own current version, and the OpenTofu
  plugin's exact pin), three times: the development version, its final,
  and `patch` from it. That is 45 of its 85 lines; the estimate counted
  two short cases. The qualified words' case for the former runtime
  word also checks that the refusal wrote no file, which the estimate
  did not count.
- **Tests collected, 3 above.** The tasks name three words of neither
  form for the release command to refuse (`0.2.4.dev`, `0.2.4dev1`,
  `0.2.4.rc1`), each its own case, and the converge run added a fourth
  (`0.2.4.dev0`, T053), so the release command's cases are six, not
  two; and the former runtime word is refused written bare and written
  qualified, two cases, not one.

**What the sources' three lines are.** The plan read every use of the
runtime's type word as the provider's name. One was not:
`GCPCLIVersionChecker.csis_name()` returned the same constant as the
runtime builder, and a version checker is found by the name of the
executable it checks. Moving that constant to `gcp` alone would have
left an executable declared `gcloud` with no checker (FR-004). The
checker now returns its own constant, `GCLOUD = "gcloud"`;
`tests/pipeline/test_version_checks_gce.py` holds it.

## Decisions in this plan

- **D1. One squash, then the rename, with no tag between.** The branch
  merges first; `develop` then names the new repository everywhere, and
  `Publish` runs only in a repository of that name, so nothing can be
  published by accident before the rename. The operator renames the
  repository right after. **Alternative**: rename first, then merge;
  equal for CI's `verify`, and it leaves the documents naming the old
  address for the length of the review.
- **D2. The former words get no answer from the family** (FR-005). No
  alias is registered, no empty package is released under a former name
  to point at the new one, and the bootstrap section does not read a
  runtime written `type: gcloud`. The system's own refusals answer (R4).
- **D3. The projects are created the way 0.2.3 proved** (R7): the
  development version is tagged, its `Publish` run fails at the index
  as expected, the operator uploads that run's own build with a token,
  gives each project its publisher, and the run's failed job is rerun
  and passes. **Alternative**: a token in the environment when `just
  release` runs, which uploads the local build before the tag. Refused:
  the workflow's build of the same version may differ from the local
  one, the index refuses a second file under one name, and the version
  could not be cut again.
- **D4. `just release` takes a development version only when it is
  written out** (`just release 0.2.4.dev1`); a part still gives a final
  (R8). **Alternative**: cs-image-system's scheme, where a part opens a
  development version. Refused: the family releases finals, and this
  specification needs one development version, not a new habit.
- **D5. The tests' copy of the system's starter has its runtime word
  rewritten** (R6), in test support, until the floor on the system is a
  release whose starters write `gcp`; the support's docstring says when
  it goes.
- **D6. The old rows of the former-namespace test go** (R4): the rule
  keeps no list, so the `gcloud-*` rows prove what the `tf-gcp/` and
  `gcs-state/` rows proved.
- **D7. The package READMEs link the README's install section** and do
  not restate it (Principle VIII), so the statement of what
  cs-image-system's extra is still called lives in one file.
- **D8. Version**: 0.2.4.dev1, then 0.2.4, for the three and the root
  (FR-012). No SDK floor moves.
- **D9. The constitution's amendment is 1.0.1** (FR-009): the title,
  the version line's version and date, and one entry in the record of
  amendments naming the former title and the operator's approval of
  2026-12-06. No principle and no other sentence changes.

## What the plan found that the specification does not say

Each is decided above; none changes a requirement. They are written
here so the operator sees them before the tasks.

1. **The first attempt of the development version's `Publish` run
   fails, on purpose** (D3). The specification says the development
   version is uploaded with a token before any project has a publisher;
   the plan adds that the upload is of the workflow's own build, and
   that the same run is rerun to green.
2. **The release command changes** (D4): it must take `0.2.4.dev1`.
3. **The family's tests read cs-image-system's starters**, which write
   `type: gcloud` until that repository's own change (D5).
4. **The runtime word is written in a second place in a
   configuration**: the key of a tree's own image-source blocks (R4).
   The install document's list of what to rewrite includes it.
5. **The runtime's former qualified word** (`gcloud-runtime/gcloud`) is
   refused by the unknown-word line, not the former-namespace line,
   since both its parts changed (R4). User Story 2's second scenario
   holds as written for the other words.
6. **Links elsewhere into `packages/gcloud-*` paths break at the
   merge**, not at the release: GitHub's redirect covers the
   repository's name, not a path inside it (R9, R11).
7. **The search of SC-002 meets a fifth kind of line**: a former word
   written in order to be refused or rewritten (the refusal's tests, the
   install document's table, the starter copy). The plan reads these as
   no statement that the family is named `gcloud`; the records count
   them apart (quickstart boxes 4 and 5).

## The statements this change makes false (Principle X)

### Here, corrected by this change

| Where | What |
| --- | --- |
| `README.md` | the title, the family's names, and the install section (FR-009): the three `gcp` distributions by name; that cs-image-system's extra names them from its own later release and is called `gcloud` until then; what a configuration rewrites ([contracts/names.md](contracts/names.md)); that the system's line naming the `gcloud` extra is not to be followed; that the two sets are not installed together |
| the three package READMEs | the names throughout; their install lines become a link to the README's section (D7); the five links into cs-image-system-3's AWS packages point at the AWS family's repository (cs-image-system's specification 007, T085) |
| `docs/CONFIGURATION.md` | the runtime's type word, the qualified words, the image-source key |
| `docs/RELEASING.md` | the projects' and the repository's names; "A project new to the index" says the order of [contracts/first-release.md](contracts/first-release.md) for the case where no project exists yet; a development version written out; its correction of 2026-12-04 stays as history |
| the four manifests | names, URLs, descriptions, entry points, the internal pin, the test paths, the bump configuration |
| `.github/workflows/publish.yml` | the repository it runs in; the manifest it reads the version from |
| `Justfile`, `scripts/release`, `scripts/full-test-legs` | the packages' names; the `full-test` comment that names two starter legs the script does not hold |
| `.specify/memory/constitution.md` | the title (D9) |
| the tests and the fixture | imports, namespaces, the fixture's `type: gcp`, docstrings that name the packages |
| `uv.lock` | regenerated |

Kept as they are, as records of history: `specs/001-installable-rule/`,
and this specification's own files.

### Elsewhere, each that repository's own change, named and not made

| Repository | What becomes false | When |
| --- | --- | --- |
| cs-image-system (cs-image-system-3) | its `gcloud` extra and `all`; its table of words and the line for `type: gcloud`, which should say to write `gcp` (FR-008); `scripts/with-released-families`, `scripts/starter-tree`; the starters `standard-gce` and `complete` and the skeleton's `Justfile` and `CI_SETUP.md`; one test's import of `cs_image_system.gcloud_runtime`; its documents, nine package READMEs and `REMINDERS.md` (research R11 has the counts) | a specification of its own, after its specification 007 merges. Until then its extra installs the former distributions at 0.2.3 and nothing of it breaks, except the links below |
| cs-image-system, the AWS family (cs-image-system-aws) | links into this repository's `packages/gcloud-*` paths | broken from this branch's merge until each is repointed |
| the reference (cs-image-system-testconfig) | `type: gcloud` in `cfg/runtime-builders.yml`; five module stamps naming `gcloud-runtime` (the system re-stamps them itself); the skeleton's lines naming the extra | its own specification, with the system's release that carries the rename (FR-010) |
| the five starter repositories on GitHub | `type: gcloud` and the extra, as cs-image-system's starters write them | regenerated by cs-image-system at its release |
| cs-image-system-azure-plugin | a type-check path naming `packages/gcloud-runtime-plugin/src`, which it never held | its own, whenever that file is next touched |
| cs-image-system's specification 007 | T085 points at this release | already reworded there; it ticks when 0.2.4 is out |

The operator's own, not documents: the local checkout's folder name,
the editor workspace that lists it, and local remotes (quickstart box 8
sets this checkout's).

## Project Structure

### Documentation (this feature)

```text
specs/002-rename-repository/
├── spec.md
├── plan.md                    # this file
├── research.md                # R1-R12
├── data-model.md
├── contracts/names.md         # the names, what stays, what a former word gets
├── contracts/first-release.md # the order for names new to the index
├── quickstart.md              # 16 boxes
├── checklists/requirements.md
└── tasks.md                   # /speckit-tasks
```

### Source Code (repository root), after the change

```text
packages/gcp-runtime-plugin/   # was gcloud-runtime-plugin
  src/cs_image_system/gcp_runtime/        # was gcloud_runtime
packages/gcp-tofu-plugin/      # was gcloud-tofu-plugin
  src/cs_image_system/gcp_tofu_plugin/    # was gcloud_tofu_plugin
packages/gcp-state-plugin/     # was gcloud-state-plugin
  src/cs_image_system/gcp_state_plugin/   # was gcloud_state_plugin
tests/fixture/cfg/runtime-builders.yml    # type: gcp (the runtime keeps its name)
tests/golden/                             # unmoved
tests/pipeline/test_qualified_words.py    # the refusals
tests/pipeline/starter_support.py         # the starter copy (D5)
tests/tooling/                            # the release's development version
scripts/release, scripts/full-test-legs, Justfile, pyproject.toml, uv.lock
.github/workflows/publish.yml
README.md, docs/CONFIGURATION.md, docs/RELEASING.md
.specify/memory/constitution.md           # 1.0.1, the title
```

**Structure Decision**: the layout is unchanged; three directories and
three import packages are moved with `git mv`, so their history
follows, and no file's own name changes (they already say `gcp`, `gcs`
or `gce`).

## Delivery order

1. **Before**: the figures of the Budget and the golden's tree id are
   the left side (research R1, R2).
2. **Tests first**, seen to fail on the unrenamed tree: the fixture
   written `type: gcp`; the bare former word refused; the former
   namespaces' rows; the release script's development version.
3. **The moves and the names** (User Story 1): the directories and
   import packages; the manifests and entry points; the runtime word,
   its catalog keys and its other registrations; the root manifest, the
   Justfile, the scripts, the `Publish` workflow; the tests and the
   fixture; `just lock`, `just init` (the environment must lose the
   former editable installs before anything runs, or both namespaces
   are present at once).
4. **The golden**: `just test`; the `git diff` of quickstart box 2
   prints nothing.
5. **The starter copy** (D5) and **the release command** (D4), each
   with its tests.
6. **The documents**: the README's install section, the package
   READMEs with T085's five links, `docs/CONFIGURATION.md`,
   `docs/RELEASING.md`, the constitution's amendment.
7. **The proofs on the branch**: quickstart boxes 1 to 7; converge, by
   an independent reader.
8. **On the operator's word**: the squash-merge into `develop`, the
   branch kept.
9. **The operator's order** (contracts/first-release.md, quickstart
   boxes 8 to 14): the rename; the two access changes; the `live` run;
   0.2.4.dev1 and its upload; the publishers; the rerun; 0.2.4.
10. **After the release**: quickstart boxes 15 and 16; the records; the
    status line and the index row.

A stop is possible after step 8 with nothing half done: until the
rename, the merged tree builds, tests and passes CI, and publishes
nothing. Between the rename and step 9's access changes only the
`live` job, which runs when dispatched, cannot sign in.

## Complexity Tracking

No violation to justify.

## Definition of done

`/speckit-tasks` ends the task list with: the converge run and any task
it appends; the quickstart walked, each box's result recorded; the
squash-merge, the branch kept; the release (0.2.4.dev1, then 0.2.4)
with every run it started green, the development version's rerun
among them; the `live` run of SC-006; and the status line and the index
row saying **complete**. The other repositories' specifications are
named in the records and are not conditions of this one (spec,
Clarifications).
