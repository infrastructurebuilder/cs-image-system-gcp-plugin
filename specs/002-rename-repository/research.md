# Research: the Google Cloud family is named gcp

Measured on `feature/002-rename-repository` at `e42b11b`, 2026-12-06.
Counts are of tracked files outside `specs/`. What is read from
cs-image-system is read from its checkout at `7a019582` and from the
release this repository's lock holds, 0.1.17.dev1.

## R1. Where the former names are written here

| Form | Occurrences | Files |
| --- | ---: | ---: |
| the word `gcloud`, any use | 708 | 78 |
| the repository's address, `cs-image-system-google-cloud` | 20 | 9 |
| the distributions, `cs-image-system-gcloud-*` | 67 | 13 |
| the import package `gcloud_runtime` | 78 | 35 |
| the import package `gcloud_tofu_plugin` | 21 | 10 |
| the import package `gcloud_state_plugin` | 17 | 9 |
| the namespace or directory `gcloud-runtime` | 65 | 17 |
| the namespace or directory `gcloud-tofu` | 51 | 14 |
| the namespace or directory `gcloud-state` | 40 | 13 |
| a runtime written `type: gcloud` | 9 | 4 |
| the extra, `[gcloud]` | 8 | 6 |
| the fixture runtime's name, `gcloud-east1` (stays) | 109 | 32 |

By place, the word `gcloud`: `tests/pipeline` 210; the two larger
package READMEs 101 each; the runtime package's sources 51; `docs` 42;
the OpenTofu package's sources 40; `README.md` 28; `uv.lock` 21; the
root manifest 16; the state package's README 15; `tests/fixture` 14;
`tests/tooling` 13; `tests/golden` 10; the rest under 10 each.

The provider word itself is written in the sources in few places:

- the runtime's registered word, twice (`GCP_RUNTIME` in
  `gcp_runtime_builders.py`, `GCP` in `gcp_runtime_models.py`), and the
  state plugin's copy of it (`GCLOUD_RUNTIME_TYPE` in
  `gcs_state_builder.py`);
- the name the runtime's provider-specific image registers under
  (`gcp_provider_specific_image.py`);
- the bootstrap section's three reads of a tree's runtime by its type
  (`bootstrap.py`);
- the package's test support, which finds a fixture's runtimes by their
  type (`testing.py`, three places);
- the shipped image-source catalog, whose blocks are keyed by the
  runtime word (`data/image-sources.yml`, five `gcloud:` keys);
- `image_source_package`, the import path the catalog is read from.

Everything else in the sources that says `gcloud` names Google's
command-line tool: the executable a runtime declares and runs
(`gcloud_binary`, `executable: "gcloud"`), the commands it builds, the
on-image install of the CLI, and the sign-in the session module names.

## R2. What does not move

**Decision**: the service words (`gcs`, `tofu-gce`, `tf-gcp`,
`tf-gcp-pd`, `tf-gcp-gcs`, `tf-gcp-filestore`), the bootstrap section's
name (`gcp`), the Terraform modules' directory names (`bootstrap_gcp`,
`gce_instance`, `gcp_storage_*`), the source files' names (already
`gcp_*`, `gcs_*`, `tf_gcp_*`), every use of `gcloud` that names the
command-line tool, and the fixture runtime's name `gcloud-east1` stay.

**The golden is expected not to move at all.** Its 48 files hold the
word `gcloud` in 10 lines of two files, and every one is either the
fixture runtime's name in a comment (`gcloud-east1`) or the
command-line tool (`command -v gcloud`, "gcloud CLI"). It names no
distribution, no import package, no namespace and no runtime type. So
FR-006's "change only where it names a renamed package or word" comes
to no file. The left side of the comparison is the tree
`tests/golden` at `e42b11b`, id
`9d8c8acf69933516b977dedaf93f9982beb7a409`; after the rename `git diff
e42b11b -- tests/golden` must print nothing, and a file that moves is
a finding to read and explain, not to accept.

**Rationale**: the specification (FR-004, FR-006, Clarifications).

## R3. The namespaces follow the distributions

A plugin's namespace is not written anywhere: the system derives it
from the distribution that declares the entry point, dropping
`cs-image-system-` and `-plugin`
(`cs_image_system.engine.loader.namespace_of_distribution`). Renaming
the three distributions therefore renames the namespaces to
`gcp-runtime`, `gcp-tofu` and `gcp-state` with no further change, and
the qualified words become `gcp-runtime/gcp`, `gcp-tofu/tofu-gce`,
`gcp-tofu/tf-gcp-pd`, `gcp-state/gcs` and so on.

The entry points' own names say the former word too and are renamed
with the packages (contracts/names.md): the runtime's `gcloud`, the
instance plugin's `gcloud-tofu-plugin`, the state plugin's
`gcloud_state_plugin`; the module entry point's value and the bootstrap
entry point's value name the import package. The bootstrap entry
point's name, `gcp`, stays.

## R4. What a former word gets

Read from the system's sources; nothing here adds a rule (FR-005).

| Written | Refusal | What it carries |
| --- | --- | --- |
| `type: gcloud`, no umbrella installed (this repository's environment) | `UnknownTypeError` (`cs_image_system.base.registry`) | the word; the words the installed plugins register under the classification, `gcp` among them |
| `type: gcloud`, the umbrella installed | the same error; its line is composed by the umbrella's table (`cs_image_system.extras.unknown_type_message`) | "install the extra", naming `cs-image-system[gcloud]`: the table still maps the word, until cs-image-system's own change |
| `gcloud-tofu/tofu-gce`, `gcloud-tofu/tf-gcp-pd` (and the other storage words), `gcloud-state/gcs` | `UnknownPrefixError` (`cs_image_system.engine.orchestrator`) | the word as written; the namespace no plugin has; the installed qualified form (`gcp-tofu/tofu-gce`, ...) and the bare word |
| `gcloud-runtime/gcp` | `UnknownPrefixError` | the installed form `gcp-runtime/gcp` and the bare `gcp` |
| `gcloud-runtime/gcloud` | `UnknownTypeError`: the namespace and the word are both gone, so no installed plugin holds the bare word and the prefix rule does not apply | as the first two rows (the umbrella's table reads a qualified word by its name) |

All five are one configuration error at load; nothing is generated or
applied. No list of former namespaces is kept by the system: the rule
reads the registry alone, so it needs no change to refuse these.

The specification's second acceptance scenario of User Story 2 says a
former namespace "is refused as cs-image-system already refuses a
renamed plugin's former namespace". That holds for the instance,
storage and state words, whose bare words are unchanged. For the
runtime both parts changed, so its former qualified word is refused by
the unknown-word line instead (last row). The tests assert each case
by the refusal's fields, never its sentence (Principle IX).

Today's test of the rule
(`tests/pipeline/test_qualified_words.py::test_a_former_namespace_is_refused_naming_the_installed_form`)
has two rows, the namespaces specification 016 retired (`tf-gcp/`,
`gcs-state/`). They prove the same rule the new rows prove.

**Decision**: the rows become the three `gcloud-*` namespaces (the
instance word, a storage word, the state word, and the runtime's two
forms); the two older rows are removed, since the rule keeps no list
and one former namespace proves what another does. One new case covers
the bare word.

The runtime word is written in a second place in a configuration: a
tree's own image-source blocks (`cfg/image-sources*.yml`) are keyed by
it. `validate` already names a tree key that names no installed
runtime (`ImageSourceCatalog.unread_tree_keys`), so a tree block still
keyed `gcloud:` is named, not silently ignored. The install document
lists the key among what a configuration rewrites.

## R5. Both sets installed

The specification adds no rule for the former and the new
distributions in one environment and asks the plan to read what the
system's existing rules say. Read from the sources, four answer:

1. **A bare service word is ambiguous.** `tofu-gce`, the `tf-gcp*`
   words and `gcs` are each registered by two different classes from
   two namespaces, so a bare one is refused
   (`AmbiguousTypeError`: "... is ambiguous ...: 2 plugins register it;
   write one of ...").
2. **`preflight` says so first**: "plugins: ... both register ... a
   bare word is refused as ambiguous -- uninstall one, or reinstall"
   (`SharedBareWords`, cs-image-system's specification 016, FR-010).
3. **Both bootstrap sections are skipped**: both register the section
   `gcp` ("Plugins ... are both skipped: both register bootstrap
   section 'gcp'").
4. **The Terraform modules refuse**: both runtime packages ship
   `bootstrap_gcp`, `gce_instance` and the three storage modules
   ("terraform module ... is shipped by two distributions").

Which of these an operator meets first depends on the command. The
loader's own collision rules (one kind defined twice, one
classification with two defaults) may also apply and are not read
here.

**Decision**: the install document says only what the specification
asks (do not install both; remove the former first, or install the
system without its `gcloud` extra). What the system prints is observed
once, in a throwaway environment, and recorded (quickstart step 8): it
is not a standing test, since it proves cs-image-system's rules, which
are that repository's to hold.

## R6. The system's starters the tests read

`tests/pipeline/test_bootstrap_gcp.py` copies `standard-gce` from the
**installed** system's starters (`tests/pipeline/starter_support.py`)
and runs the family's bootstrap section over it. At the lock's
0.1.17.dev1 that starter writes `type: gcloud` at
`cfg/runtime-builders.yml` (so does `complete`). The section finds a
tree's Google Cloud runtime by its type; renamed, it looks for `gcp`
and no longer finds the starter's runtime, so the section's defaults
are gone and the tests fail.

The starters are cs-image-system's and change with its own
specification (FR-008); this one must pass its acceptance tests without
waiting for it (FR-007).

**Decision**: test support rewrites the runtime word in its copy of a
starter (`type: gcloud` to `type: gcp`, in `cfg/runtime-builders.yml`
alone) while the installed starter still writes the former word, and
says in its docstring when it goes: when the floor on the system
reaches the release whose starters write `gcp`.

**Alternatives considered**: the bootstrap section answering to both
words (refused: FR-005, no answer for the former word); a starter of
this repository's own (refused: a second copy of the system's starter,
Principle VIII); waiting for cs-image-system (refused: FR-008).

## R7. The index

Asked on 2026-12-06: `cs-image-system-gcp-runtime-plugin`,
`cs-image-system-gcp-tofu-plugin` and `cs-image-system-gcp-state-plugin`
exist on neither TestPyPI nor PyPI (404 on both). The former runtime
project holds releases to 0.2.3; the former OpenTofu and state projects
hold 0.2.3 alone.

What 0.2.3 taught (`docs/RELEASING.md`, "A project new to the index"):
only a user's upload creates a project; a workflow's trusted-publishing
exchange cannot; and TestPyPI holds one pending publisher per
configuration, so three new names cannot all be given one. This time
all three names are new, so the tag's `Publish` run has no publisher to
match at all and fails at the exchange (`invalid-publisher`), before
any upload.

**Decision (D3 in the plan)**: the development version 0.2.4.dev1 is
cut and tagged as any release is; its tag's `Publish` run builds the
three and fails at the exchange, as expected; the operator uploads
that run's own build with a token typed for the upload, which creates
the three projects; the operator gives each its trusted publisher,
naming the renamed repository; the run's failed job is rerun and
passes, finding every file already there. The first release, 0.2.4, is
then tagged and uploaded by the workflow with no token.

**Rationale**: it is the procedure 0.2.3 proved, with all three names
new. The rerun proves the renamed repository's right to publish before
the release that needs it. Uploading the run's own build keeps the
rerun's files identical to the index's, so it skips them and does not
meet a second, different file under one name, which an index refuses.

**Alternatives considered**: a token in the environment when `just
release` runs (the script's existing path uploads its local build
before tagging). Refused: the local build and the workflow's build of
one version are not guaranteed identical (the build backend's version
is not pinned), and the workflow would then fail on a version that can
never be cut again. A build by hand with no tag: refused, the Justfile
is the entry point and the tag records what was uploaded.

An index limits the projects one account creates in a day (PyPI
refused a fifth at cs-image-system's 0.1.1; TestPyPI's own figure is
not known here). Three are needed; the upload is made on a day no
other new project is, and if one of the three is refused the release
waits until all three exist (the specification's edge case).

A development version sorts before its release, so an installation
that asks for a release never takes it; an exact pin still installs it,
which is how `just published 0.2.4.dev1` checks it.

## R8. The release tooling and a development version

`scripts/release` accepts a part (`major`, `minor`, `patch`) or a
version of the form `X.Y.Z`, and the bump configuration parses nothing
else. cs-image-system's own scheme has a `.devN` stage; the families'
does not.

**Decision (D4)**: a version written out may be `X.Y.Z.devN`; a part
still gives a final version. The bump configuration parses and writes
both forms. `.github/workflows/publish.yml` already compares the tag
with the manifest's version as text and needs no change for it.

**Rationale**: FR-011 needs one development version built from the
tree by the family's own release command. Nothing else changes for a
final release.

## R9. What a rename on GitHub carries, and what names the repository

Carried by GitHub with the repository: its history, branches, tags,
issues, settings, environments (`pypi`, `testpypi`) and secrets
(`GCP_SERVICE_ACCOUNT`, `GCP_WORKLOAD_IDENTITY_PROVIDER`), read on
2026-12-06; the default branch is `develop`, the repository public. The
old address redirects while no repository takes the old name.
`infrastructurebuilder/cs-image-system-gcp-plugin` does not exist
(404).

Named by the repository's name, so broken by the rename until changed:

| What | Where | Whose change |
| --- | --- | --- |
| the `Publish` workflow's own condition | `.github/workflows/publish.yml`, `if: github.repository == ...` | this specification's work |
| each index project's trusted publisher | TestPyPI (and PyPI at 1.0) | the operator, for the three new projects (R7) |
| the Google Cloud federation's admission and the service account's binding | Google Cloud IAM (R10) | the operator |

A redirect covers the repository's name, not a path inside it: a link
elsewhere into `packages/gcloud-*-plugin/...` on `develop` stops
resolving when this branch merges (R11).

## R10. The live check's access, as it stands

Read on 2026-12-06 (two read-only calls; nothing changed):

- The provider `github` of the pool `github`, project `csis-sandbox`:
  its condition is `assertion.repository in
  ['infrastructurebuilder/cs-image-system-testconfig',
  'infrastructurebuilder/cs-image-system-google-cloud']`; it maps
  `attribute.repository` and `google.subject` and no repository id. So
  it admits by name, as the specification assumed.
- The service account `csis-github-readonly` grants
  `roles/iam.workloadIdentityUser` to two members, each the pool's
  `attribute.repository/<owner>/<name>` for one of the same two
  repositories.

**The two changes, the operator's** (quickstart step 5 holds the exact
commands): the condition's second name becomes
`infrastructurebuilder/cs-image-system-gcp-plugin`; the service
account gains the member for that name and loses the member for the
former one. The reference's name is untouched in both. Both are due
right after the rename and before the `live` job is next dispatched.

## R11. The statements elsewhere

Counted on 2026-12-06, outside each repository's `specs/`, history and
lock.

| Repository | What names the family | Counts |
| --- | --- | --- |
| cs-image-system (cs-image-system-3) | the address in 22 files (119); the namespaces in 23 files (148); the distributions in 6 files (22); the extra in 19 files (39); `type: gcloud` in 5 files; an image-source key `gcloud:` in 2 documents | by place: `docs/examples` 11 files, `tests` 8, `docs` 7, `scripts` 2, nine package READMEs, `pyproject.toml`, `src/cs_image_system/extras.py`, `tests/cloud_starters`, `README.md`, `GOLDEN.md`, `REMINDERS.md` |
| the reference (cs-image-system-testconfig) | `cfg/runtime-builders.yml` (`type: gcloud`); five module stamps (`tfmodules/*/.csis-module`, `plugin: gcloud-runtime`); `CI_SETUP.md` and `Justfile` (the starter skeleton's lines naming the extra) | 9 lines |
| the AWS family (cs-image-system-aws) | its three package READMEs link this repository's runtime README by its path; `scripts/installable` and its test name this repository's specification 001 (a record of where the script came from) | 5 files |
| cs-image-system-azure-plugin | a type-check path, `packages/gcloud-runtime-plugin/src`, which that repository does not hold | 1 line |
| the Okta plugin, the mkosi and Packer plugin repositories, the starter tree | nothing | 0 |

In cs-image-system the names are of five kinds: the mechanism (the
`gcloud` extra and `all` in `pyproject.toml`, the table of words and
its refusal line in `extras.py`, `scripts/with-released-families`,
`scripts/starter-tree`); the starters (`standard-gce` and `complete`
write `type: gcloud`; the skeleton's `Justfile` and `CI_SETUP.md` name
the extra); the tests (one imports `cs_image_system.gcloud_runtime`);
the documents and package READMEs (links into this repository's
`packages/gcloud-*` paths among them); the reminders.

Nothing of cs-image-system breaks at this family's release: its extra
ranges on the former distributions (`>=0.2,<0.3`), which stay at 0.2.3
(FR-012), so its `test-cloud-starters` and the recipes that drive the
reference keep installing them. What does break, at this branch's
merge, is each link into a `packages/gcloud-*` path on `develop`.

The reference's module stamps need no hand edit: the system already
re-stamps a copy nobody edited whose stamp names another plugin than
the one that ships the module now (`module_verdict`, "moved").

## R12. What does not ride in 0.2.4

0.2.4 is the names and the link corrections (FR-012), nothing else.
One thing a reader may expect and will not find: the family does not
yet declare its vendor image keys (`vendor_image_keys()`, the
contract's 0.5.6, cs-image-system's specification 007); the system
keeps reading the four keys it read before for a runtime that has not
declared. That is behaviour, so it is a specification of its own.
