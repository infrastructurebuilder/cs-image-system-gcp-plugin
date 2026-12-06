# Feature Specification: The Google Cloud family is named gcp: its repository, its packages and its provider word

**Feature Directory**: `specs/002-rename-repository`

**Feature Branch**: `feature/002-rename-repository` (to be created from `develop` when planning starts)

**Created**: 2026-12-06

**Status**: Drafted, 2026-12-06; widened the same day to rename `gcloud` to `gcp` throughout

**Input**: User description: "rename repo to cs-image-system-gcp-plugin" (the operator, 2026-12-06, for this repository), then "widen Google Cloud spec 002 to rename gcloud to gcp" (the same day), after the operator asked whether the Google Cloud plugins should all say "gcp" instead of "gcloud": "I know it'd be a lot of resetting and churn, but that seems like a consistency issue that could be addressed while we have no real google resources in play".

**Users served**: a plugin author who maintains or forks the family and
finds it, its packages and its words by the name its siblings follow;
operators and an adopting team, who write the family's words in their
configurations and install it by its extra; the operator who releases
the family, whose release must keep publishing.

**Advances (GOALS.md)**: none: a name serves no founding requirement of
the system; it makes the Google Cloud family named one way everywhere, as
the AWS family is named `aws` everywhere, so a reader and a configuration
author find it where the name says it is.

## Why

The Google Cloud provider family speaks three vocabularies at once. Its
repository is `infrastructurebuilder/cs-image-system-google-cloud`; its
extra, its runtime's type word, its three distributions
(`cs-image-system-gcloud-runtime-plugin`, `cs-image-system-gcloud-tofu-plugin`,
`cs-image-system-gcloud-state-plugin`), its import packages and its
namespaces say `gcloud`, the name of Google's command-line tool; its
Terraform words (`tf-gcp`, `tf-gcp-pd`, `tf-gcp-gcs`, `tf-gcp-filestore`)
and its bootstrap section already say `gcp`. The AWS family, the model
the system's names follow, says `aws` at every level. Specification 016
of cs-image-system named the packages `gcloud-*` two days ago; the
operator now decides the family is `gcp` throughout, while no real
Google Cloud resource depends on any of these names, so the change costs
only the work and the churn.

The family is renamed at every level that names the provider: the
repository becomes `infrastructurebuilder/cs-image-system-gcp-plugin`;
the extra, the runtime type word, the distributions, the import packages
and the namespaces become `gcp`. The words that name Google Cloud's own
services stay as they are, as the AWS family's `s3` and `ebs` do: `gcs`
(the storage service), `tofu-gce` (the compute service's instance root),
`tf-gcp-pd`, `tf-gcp-gcs`, `tf-gcp-filestore`; and `gcloud` stays where it
names Google's command-line tool itself (the executable a runtime runs).

A name is written in more places than its package: in this repository's
documents, manifests, tests, fixture and release workflow; in
cs-image-system's extras, its mechanism for families released elsewhere,
its documents, starters and tests (it names the repository in about two
dozen files, and the `gcloud` extra and word in more); in the reference
configuration, which declares a `gcloud` runtime; and in the index's
record of who may publish the family's packages. A rename that leaves any
of these behind leaves a wrong statement, a configuration that no longer
loads, or a release that can no longer publish.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The family is gcp everywhere (Priority: P1)

A plugin author, an operator or an adopting team finds the Google Cloud
family by one name: its repository, its packages, its extra and the word
a configuration writes for its runtime all say `gcp`.

**Why this priority**: this is the rename.

**Independent Test**: a search of the system's repositories finds the
family's provider named `gcloud` nowhere but in records of history and in
names of Google's command-line tool; a configuration whose runtime is
written `type: gcp` loads, validates and emits.

**Acceptance Scenarios**:

1. **Given** the renamed repository, **When** someone opens
   `github.com/infrastructurebuilder/cs-image-system-gcp-plugin`,
   **Then** they reach the family's repository with its full history,
   branches, tags and settings.
2. **Given** a configuration that declares a Google Cloud runtime as
   `type: gcp` (bare) or by its qualified word, **When** it is loaded,
   validated and run dry, **Then** it behaves as the same configuration
   written `type: gcloud` did before the rename.
3. **Given** the system installed with the `gcp` extra, **When** a tree
   names the family's words, **Then** the family is installed and loads.
4. **Given** the documents, manifests, starters and tests of this
   repository and of the system's other repositories, **When** they name
   the family, its packages, its extra or its runtime word, **Then** they
   name the `gcp` forms.

---

### User Story 2 - An old configuration is told what changed (Priority: P2)

An operator whose configuration still writes `type: gcloud`, names the
`gcloud` extra, or uses a qualified word with a `gcloud-*` namespace runs
a command after the rename.

**Why this priority**: a word that silently stops working strands the
operator; one line saying what to write instead does not.

**Independent Test**: a configuration that writes the former runtime
word or a former namespace is refused at load, in one line that names
the words the installed plugins register, `gcp` among them; nothing is
generated or applied.

**Acceptance Scenarios**:

1. **Given** a configuration with `type: gcloud`, **When** it is loaded,
   **Then** the load is refused and the message names the runtime words
   that are registered, `gcp` among them.
2. **Given** a configuration with a qualified word in a former namespace
   (`gcloud-runtime/...`, `gcloud-tofu/...`, `gcloud-state/...`),
   **When** it is loaded, **Then** it is refused as cs-image-system
   already refuses a renamed plugin's former namespace.
3. **Given** the reference configuration, **When** the rename is taken,
   **Then** its runtime is written `type: gcp` and its checks pass with no
   change of its emission that is the tree's own.

---

### User Story 3 - A release still publishes (Priority: P3)

The operator who releases the family cuts its first release after the
rename, and it publishes as releases did before: from the repository's
own workflow, with no upload token stored anywhere.

**Why this priority**: the renamed distributions are new names on the
index; a first release that cannot create them blocks every later one.

**Independent Test**: the first release after the rename publishes all
three `gcp` distributions from the renamed repository's workflow, and
they install; the system's release names the family by its new extra and
distributions.

**Acceptance Scenarios**:

1. **Given** the three new distribution names, **When** the family's
   first release after the rename is cut, **Then** each name exists on
   the index, publishes from the renamed repository's workflow and
   installs.
2. **Given** the index's record of who may publish, **When** the rename
   is done, **Then** each new project names the renamed repository, its
   publish workflow and its environment, before the release that needs it
   is tagged.
3. **Given** cs-image-system's next release, **When** it is installed with
   the `gcp` extra, **Then** it installs the family's `gcp` distributions.

### Edge Cases

- A statement that records history (a past incident, a change log entry,
  a completed specification's records, an earlier release's metadata)
  names the repository, the packages and the words as they were then: it
  keeps its words, and only a link that would otherwise break is pointed
  at the new address.
- `gcloud` that names Google's command-line tool (a runtime's
  executable, a document telling an operator to run `gcloud auth ...`) is
  not the family's name and stays.
- The bootstrap section is already named `gcp`; its name does not move.
- The former distributions keep their releases on the index; nothing new
  is published under them, and no published release is changed.
- A local checkout of the repository keeps working after the rename (its
  `origin` may name the old address, which redirects); the operator's own
  checkouts and the editor workspace that lists them are the operator's.
- The rename must not collide with an existing repository or project of
  the new names (none exists on 2026-12-06).
- cs-image-system's specification 007 is still in progress and edits the
  same mechanism and extras; cs-image-system's side of this rename starts
  after 007's phase 3 merges.

## Requirements *(mandatory)*

### Functional Requirements

**The family's names**

- **FR-001**: The repository MUST be named
  `infrastructurebuilder/cs-image-system-gcp-plugin`, with its history,
  branches, tags, issues, settings and secrets kept, and the old address
  MUST keep reaching it.
- **FR-002**: The family's distributions MUST be named
  `cs-image-system-gcp-runtime-plugin`, `cs-image-system-gcp-tofu-plugin`
  and `cs-image-system-gcp-state-plugin`; their import packages,
  namespaces and entry points MUST be named for `gcp` in the same way.
- **FR-003**: The runtime's type word MUST be `gcp`, bare and qualified.
- **FR-004**: The words that name Google Cloud's services (`gcs`,
  `tofu-gce`, `tf-gcp`, `tf-gcp-pd`, `tf-gcp-gcs`, `tf-gcp-filestore`) and
  every use of `gcloud` that names Google's command-line tool MUST NOT
  change.
- **FR-005**: A configuration that writes the former runtime word or a
  former namespace MUST be refused at load in one line naming the
  registered words, and nothing generated or applied.

**What the family emits and proves**

- **FR-006**: With the family's words written in their new forms, every
  command MUST behave and emit as before; the family's golden MUST be
  read file by file and change only where it names a renamed package or
  word.
- **FR-007**: This repository's acceptance tests MUST pass after the
  rename.

**The system and the other repositories**

- **FR-008**: cs-image-system MUST install the family by a `gcp` extra
  (and `all`), by range on the family's own releases, and its mechanism
  for families released elsewhere, its words table and its refusal of an
  absent extra MUST name `gcp`; that change is cs-image-system's own,
  made by a specification in that repository after its specification 007
  merges, and its acceptance tests MUST pass.
- **FR-009**: Every statement in this repository and in the system's other
  repositories (cs-image-system's documents, starters, tests and
  reminders; the reference configuration and the starters) that names the
  family's repository, packages, extra or runtime word MUST name the new
  forms, except statements that record history; each repository's change
  goes through that repository's own branch and merge.
- **FR-010**: The reference configuration MUST write its Google Cloud
  runtime as `type: gcp` and take the system's release that carries the
  rename with its checks passing.

**Releasing**

- **FR-011**: Each new distribution name MUST exist on the index and name
  the renamed repository's publish workflow and environment as its
  trusted publisher before the release that needs it is tagged; the
  family's release MUST publish with no upload token stored anywhere.

### Key Entities

- **The family's names**: its repository's address, its three
  distributions, their import packages, namespaces and entry points, its
  extra, its runtime's type word.
- **The service words**: the words that name Google Cloud's services, and
  the command-line tool's name, which do not change.
- **A statement naming the family**: a link, a name in prose, a manifest's
  URL or dependency, a configuration's `type:`, a test's expectation, a
  release record.
- **The publishing record**: the index's list of repositories and
  workflows allowed to publish each of the family's packages.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The repository answers at its new address, and the old
  address reaches it too.
- **SC-002**: A search of the system's repositories finds zero statements
  naming the family's provider as `gcloud` (its repository, packages,
  extra or runtime word), apart from records of history and names of
  Google's command-line tool.
- **SC-003**: A configuration written with the `gcp` runtime word loads,
  validates and runs dry with its emission identical to the `gcloud`
  form's before the rename but for the renamed names; the same
  configuration written with the former word is refused in one line.
- **SC-004**: The family's first release after the rename publishes all
  three `gcp` distributions with no stored token, and they install; the
  system's next release installs them through its `gcp` extra.
- **SC-005**: The acceptance tests of every repository the rename
  changed pass, and the reference configuration's drift check passes
  after it takes the release.

## Assumptions

- "gcp" is the family's provider name from now on; Google's own service
  names and its command-line tool keep theirs (FR-004).
- No real Google Cloud resource depends on any renamed name (the
  operator's premise): the reference configuration's Google Cloud roots
  hold nothing that a renamed word would orphan, so no state is migrated.
- The former names are refused, not kept as aliases: the system has no
  user but the operator before 1.0, and cs-image-system already refuses a
  renamed plugin's former namespace the same way.
- The operator renames the repository on GitHub, creates each new
  distribution's project on the index and gives it its trusted publisher
  (a new project on the index is created by the operator's own upload,
  as cs-image-system's specification 016 found); the work here prepares
  and corrects everything else, and says when each of the operator's
  steps is due.
- Versions move by their third number; the family's packages, the
  system's and the SDK's each move as their own rules say.
- The local checkout's folder name (`cs-image-system-google-cloud`) and
  the editor workspace are the operator's to rename; documents here name
  the repository, not anyone's folder.
- GitHub's redirect from the old name holds while no new repository takes
  the old name.
- The repository's GitHub default branch (`develop`) and its other
  settings are unchanged by this specification.
