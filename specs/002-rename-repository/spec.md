# Feature Specification: The Google Cloud family is named gcp: its repository, its packages and its provider word

**Feature Directory**: `specs/002-rename-repository`

**Feature Branch**: `feature/002-rename-repository`

**Created**: 2026-12-06

**Status**: **Complete, 2026-12-06**, under the constitution's definition of done (T052), released in 0.2.4. Merged the same day (`f0397a1`, the branch kept; [tasks.md](tasks.md), 54 of 54: the tree renamed, the former words refused, the release command taking a development version, the documents; `just full-test` passes with 221 tests and the golden unmoved; its converge run appended T053 and T054, done; `develop`'s CI passed on the merge and nothing was published; the repository renamed on GitHub and the federation admitting the new name, both by the operator the same day, T042 and T043; one `live` run passed from the new name, T044; 0.2.4.dev1 tagged, its publish refused as expected for names new to the index, T045; the three projects created by the operator's one token upload and given their trusted publishers, T046; the rerun publishing through them and 0.2.4.dev1 installable, T047; **0.2.4 released**, published by the workflow with no token and installable, every run green, T048; the quickstart's last two boxes walked as v3, T049 and T050; what is owed elsewhere recorded, T051) and the records after the release (T049 to T052). Tasks ready and planned ([plan.md](plan.md)) the same day; clarified the same day (seven questions in two sessions; Clarifications); drafted and widened to rename `gcloud` to `gcp` throughout the same day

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
operator now decides the family is `gcp` throughout, while, on the
operator's premise, no real Google Cloud resource is in play, so the
change costs only the work and the churn (Assumptions say where that
premise holds and where it does not).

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

This specification changes this repository, and names the changes the
other repositories owe; each of those is that repository's own
specification (Clarifications).

## Clarifications

### Session 2026-12-06

- Q: Is this specification finished once the Google Cloud family's own
  repository is renamed and its three `gcp` packages are released from
  it, or does it stay open until cs-image-system's release with the
  `gcp` extra and the reference configuration's `type: gcp` have also
  landed? → A: It ends on its own side: the repository renamed, the
  three `gcp` distributions published from it and installing, the
  former words refused, and this repository's acceptance tests and
  documents correct. cs-image-system's extra and documents, and the
  reference's `type: gcp`, are those repositories' own specifications,
  named here; the criteria that need them move there.
- Q: The index will not let the publish workflow create a project it
  has never held, so should each of the three new `gcp` projects get its
  first file from a separate development version uploaded before the
  release, or from the first release itself by a one-time upload with
  the operator's token? → A: A development version first: before the
  release, one development version of the three distributions, built
  from the renamed tree, is uploaded with the operator's token (typed
  once, stored nowhere); the operator gives each project its trusted
  publisher; then the first release is tagged and the workflow publishes
  it with no token.
- Q: cs-image-system's specification 007 still owes this repository one
  small release, 0.2.4, which only corrects the README links to the AWS
  packages: should it go out under the present `gcloud` names before the
  rename starts, or should those corrections ride in the first `gcp`
  release? → A: They ride in the first `gcp` release: nothing more is
  released under the former names, which end at 0.2.3; the first `gcp`
  release is 0.2.4 and carries the link corrections; specification
  007's T085 is reworded to point at that release, so 007 closes only
  after it.
- Q: After the rename the repository's `live` job cannot sign in to
  Google Cloud until the federation admits the new name, which is an
  access change only the operator makes: should this specification
  include that change and prove it with one dispatched `live` run, or
  leave the `live` job out? → A: Include the change and the proof: the
  specification names the operator's two access changes (the provider's
  condition and the service account's binding name the renamed
  repository, and the former name is removed), says when they are due,
  and is done only after one dispatched `live` run on the renamed
  repository passes.
- Q: This repository's own test fixture names its Google Cloud runtime
  `gcloud-east1`: should that name become `gcp-east1` with the rename,
  or stay as it is? → A: It stays `gcloud-east1`: it is a label an
  operator chose, not the provider word; the search for the former word
  allows it as a fourth exception, and the golden does not move on its
  account.
- Q: Until cs-image-system changes its own table of words, a real
  installation that meets `type: gcloud` is told to install the `gcloud`
  extra and not to write `gcp`: should this specification accept that
  for the window and document it, hold the first `gcp` release until
  cs-image-system's change is ready, or make the `gcp` plugin itself
  answer for the former word? → A: Accept it for the window and say so:
  the former word is refused and nothing is generated; the line names
  `gcp` where no umbrella table of words is installed and names the
  `gcloud` extra where it is; this repository's install document says
  what to rewrite, and says not to follow that line or install both
  sets of distributions; cs-image-system's specification owes the
  corrected line.
- Q: The repository's constitution carries the old name in its title
  ("cs-image-system-google-cloud Constitution"), and only the operator
  amends the constitution: should this specification carry a wording
  amendment, version 1.0.0 to 1.0.1, that gives it the new name, with
  the operator's answer here as its approval? → A: Carry it: the
  rename's work includes one wording amendment (1.0.1); the title and
  the amendment record take the new name, and no principle changes. The
  operator's answer here is the approval.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The family is gcp everywhere (Priority: P1)

A plugin author, an operator or an adopting team finds the Google Cloud
family by one name: its repository, its packages and the word a
configuration writes for its runtime all say `gcp`. The extra that
installs it is cs-image-system's, and follows by that repository's own
specification (FR-008).

**Why this priority**: this is the rename.

**Independent Test**: a search of this repository finds the family's
provider named `gcloud` nowhere but in records of history, in names of
Google's command-line tool, where it says what cs-image-system's extra
is still called, and in the fixture runtime's own name (`gcloud-east1`);
this repository's fixture, its runtime written `type: gcp`, loads,
validates and emits.

**Acceptance Scenarios**:

1. **Given** the renamed repository, **When** someone opens
   `github.com/infrastructurebuilder/cs-image-system-gcp-plugin`,
   **Then** they reach the family's repository with its full history,
   branches, tags and settings.
2. **Given** a configuration that declares a Google Cloud runtime as
   `type: gcp` (bare) or by its qualified word, **When** it is loaded,
   validated and run dry, **Then** it behaves as the same configuration
   written `type: gcloud` did before the rename.
3. **Given** the three `gcp` distributions installed beside a release
   of the system, and the former `gcloud` distributions not installed
   with them (that release's `gcloud` extra left out), **When** a tree
   names the family's words, **Then** the family loads.
4. **Given** the documents (the constitution's title among them),
   manifests, fixture and tests of this repository, **When** they name
   the family, its packages or its runtime word, **Then** they name the
   `gcp` forms.

---

### User Story 2 - An old configuration is told what changed (Priority: P2)

An operator whose configuration still writes `type: gcloud`, or uses a
qualified word with a `gcloud-*` namespace, runs a command with the
renamed family installed.

**Why this priority**: a word that silently stops working strands the
operator; one line saying what to write instead does not. The line is
the system's, not this family's: until cs-image-system changes its own
table of words, an installation that carries that table is told to
install the `gcloud` extra, and this repository's install document
carries what the line cannot (Clarifications).

**Independent Test**: in this repository's own environment, which
carries no umbrella table of words, a configuration that writes the
former runtime word or a former namespace is refused at load, in one
line that names the words the installed plugins register, `gcp` among
them; nothing is generated or applied.

**Acceptance Scenarios**:

1. **Given** a configuration with `type: gcloud` and no umbrella table
   of words installed, **When** it is loaded, **Then** the load is
   refused and the message names the runtime words that are registered,
   `gcp` among them.
2. **Given** a configuration with a qualified word in a former namespace
   (`gcloud-runtime/...`, `gcloud-tofu/...`, `gcloud-state/...`),
   **When** it is loaded, **Then** it is refused as cs-image-system
   already refuses a renamed plugin's former namespace.
3. **Given** a configuration with `type: gcloud` in an installation that
   carries cs-image-system's umbrella and its table of words, **When**
   it is loaded before cs-image-system's own change, **Then** the load
   is refused and nothing is generated, and the line names the `gcloud`
   extra; this repository's install document says to write `gcp` and
   not to follow that line.

---

### User Story 3 - A release still publishes (Priority: P3)

The operator who releases the family cuts its first release after the
rename, and it publishes as releases did before: from the repository's
own workflow, with no upload token stored anywhere. Because the index
lets no workflow create a project, the three new projects are created
first, by one development version uploaded with the operator's token,
so that the first release itself uses none (Clarifications).

**Why this priority**: the renamed distributions are new names on the
index; a first release that cannot create them blocks every later one,
and a first release published by hand would leave the renamed
repository's right to publish unproven until the release after.

**Independent Test**: the first release after the rename publishes all
three `gcp` distributions from the renamed repository's workflow, and
they install.

**Acceptance Scenarios**:

1. **Given** the three new distribution names, **When** the family's
   first release after the rename is cut, **Then** each name exists on
   the index, publishes from the renamed repository's workflow and
   installs.
2. **Given** the index's record of who may publish, **When** the rename
   is done, **Then** each new project names the renamed repository, its
   publish workflow and its environment, before the release that needs it
   is tagged.
3. **Given** an index that has never held the three new names, **When**
   one development version of the three distributions, built from the
   renamed tree, is uploaded with the operator's token, **Then** each
   project exists on the index under the operator's account, and the
   token is kept nowhere afterwards.
4. **Given** the three projects and their trusted publishers, **When**
   the first release is tagged and its tag pushed, **Then** the
   workflow's own run uploads all three distributions, and no token is
   used for that release.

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
- The constitution's title carries the repository's former name, and the
  constitution is the operator's to amend. The rename's work makes that
  one wording amendment (1.0.1) on the operator's answer in
  Clarifications, and changes nothing else in it; the amendment's own
  record names the former title, as a record of history.
- This repository's fixture names its runtime `gcloud-east1`. That is a
  label an operator chose, as any configuration's runtime name is, not
  the provider word: it keeps its name, in the fixture, the tests and
  the documents' examples, while its `type:` becomes `gcp`.
- The former distributions keep their releases on the index; their last
  is 0.2.3 (FR-012), nothing is published under them after it, and no
  published release is changed. The index pages of 0.2.3 keep their
  links into cs-image-system-3's AWS packages, which stop resolving once
  that repository's specification 007 merges: accepted (Clarifications),
  since a published release is never changed and the corrected links
  are in the `gcp` distributions' pages.
- A local checkout of the repository keeps working after the rename (its
  `origin` may name the old address, which redirects); the operator's own
  checkouts and the editor workspace that lists them are the operator's.
- The rename must not collide with an existing repository or project of
  the new names (none exists on 2026-12-06).
- The development version that creates the three projects is uploaded
  before any of them has a trusted publisher, so no workflow run can
  publish it: it is the one upload this specification makes with a
  token. It stays on the index (a version an index has held is never
  cut again), and it sorts before the first release, so an installation
  that asks for a release never takes it.
- The `live` job runs only when it is dispatched, so the rename breaks
  its sign-in to Google Cloud with no check failing: the federation
  admits a repository by its name, and the job's token carries the new
  one. Until the operator's two access changes (FR-013) the job is
  refused at sign-in, and nothing else in the repository is affected.
- The index limits how many new projects an account creates in a day;
  if it refuses one of the three, the first release is not tagged until
  all three exist and name their publisher.
- cs-image-system's specification 007 is still in progress and edits the
  same mechanism and extras; cs-image-system's own specification of its
  side of this rename starts after 007's phase 3 merges, and this one
  does not wait for it.
- In the same window, following the system's line for `type: gcloud`
  (install the `gcloud` extra) puts the former distributions beside the
  new ones. Installing both sets in one environment is not supported.
  This specification adds no rule for it: the system's existing rule for
  two plugins that claim one thing answers, and the plan reads what it
  says. The install document says to remove the former distributions
  first, or to install the system without its `gcloud` extra.
- Between this family's first `gcp` release and cs-image-system's change,
  cs-image-system's `gcloud` extra keeps installing the former
  distributions at their last release, 0.2.3, and a configuration
  installed that way keeps writing `type: gcloud`: nothing breaks, and what the
  family releases after the rename reaches such an installation only
  once cs-image-system names the new distributions.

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
  former namespace MUST be refused at load in one line, and nothing
  generated or applied. The line is the system's own: it names the
  registered words, `gcp` among them, where no umbrella table of words
  is installed (this repository's own environment), and it names the
  `gcloud` extra where cs-image-system's umbrella is installed, until
  that repository's own specification changes its table (FR-008). This
  specification's work MUST NOT add a registration of the former word
  to answer for it.

**What the family emits and proves**

- **FR-006**: With the family's words written in their new forms, every
  command MUST behave and emit as before; the family's golden MUST be
  read file by file and change only where it names a renamed package or
  word. The fixture's runtime MUST keep its name, `gcloud-east1`, so no
  line of the golden changes on that account.
- **FR-007**: This repository's acceptance tests MUST pass after the
  rename.

**The system and the other repositories**

- **FR-008**: cs-image-system's side is not this specification's work:
  installing the family by a `gcp` extra (and `all`), by range on the
  family's own releases, and naming `gcp` in its mechanism for families
  released elsewhere, its words table and its refusal of an absent
  extra, is a specification of cs-image-system's own, made after its
  specification 007 merges. Until it lands, cs-image-system's refusal
  of `type: gcloud` names the `gcloud` extra (FR-005). This
  specification MUST name that change, the corrected line among it, in
  its plan's list of the statements it makes false, and MUST NOT wait
  for it.
- **FR-009**: Every statement in this repository that names the family's
  repository, packages or runtime word MUST name the new forms, except
  statements that record history. Where this repository's documents
  tell a reader how to install the family, they MUST say what is true
  at the family's release: the three `gcp` distributions by name, and
  that cs-image-system's extra names them from its own later release.
  The same document MUST say what a configuration rewrites (the runtime
  word and the three namespaces), that the system's line naming the
  `gcloud` extra is not to be followed, and that the former and the new
  distributions are not installed together.
  The constitution's title is one of these statements: this
  specification's work MUST give it the new name by one wording
  amendment, version 1.0.0 to 1.0.1, recorded in the constitution's own
  record of amendments, and MUST change no principle and nothing else in
  it; the operator approved that amendment (Clarifications).
  The statements in the system's other repositories (cs-image-system's
  documents, starters, tests and reminders; the reference configuration
  and the starters) are corrected by those repositories' own
  specifications, each named in this one's plan.
- **FR-010**: The reference configuration's change (writing its Google
  Cloud runtime as `type: gcp` and taking the system's release that
  carries the rename) is the reference's own specification, in its own
  repository; this specification MUST name it and MUST NOT change the
  reference.

**Releasing**

- **FR-011**: Each new distribution name MUST exist on the index and name
  the renamed repository's publish workflow and environment as its
  trusted publisher before the release that needs it is tagged; the
  family's release MUST publish with no upload token stored anywhere.
  The projects come to exist by one development version of the three
  distributions, built from the renamed tree and uploaded once with the
  operator's token, typed for that upload and stored nowhere; the first
  release after the rename MUST then be uploaded by the workflow's own
  run, with no token. The family's release document MUST say this order
  for names new to the index.
- **FR-012**: Nothing more MUST be released under the former names:
  their last release stays 0.2.3. The three `gcp` distributions continue
  the family's line: the development version of FR-011 MUST be one of
  0.2.4, and their first release MUST be 0.2.4. That release MUST carry
  the corrections cs-image-system's specification 007 owes this
  repository (its T085: the READMEs' links into cs-image-system-3's AWS
  packages pointed at the AWS family's own repository), so this
  specification's work makes them; 007's T085 is reworded in its own
  repository to point at this release, and 007 closes only after it.

**The live check**

- **FR-013**: The repository's `live` job MUST sign in to Google Cloud
  after the rename. The federation's provider MUST admit the renamed
  repository and the read-only service account MUST bind it, and
  both MUST stop naming the former address. Those two access
  changes are the operator's: this specification MUST say exactly what
  each is and that both are due right after the rename, before the
  `live` job is next dispatched, and its own work MUST change no access.
  One dispatched `live` run on the renamed repository MUST pass before
  this specification is done; that run reads Google Cloud and creates
  nothing.

### Key Entities

- **The family's names**: its repository's address, its three
  distributions, their import packages, namespaces and entry points,
  its runtime's type word; and, in cs-image-system, the extra that
  installs it, which is that repository's to change.
- **The service words**: the words that name Google Cloud's services, and
  the command-line tool's name, which do not change.
- **A statement naming the family**: a link, a name in prose, a manifest's
  URL or dependency, a configuration's `type:`, a test's expectation, a
  release record.
- **The publishing record**: the index's list of repositories and
  workflows allowed to publish each of the family's packages.
- **The live check's access**: the Google Cloud federation provider's
  condition and the read-only service account's binding, which admit
  this repository's `live` job; both are the operator's to change.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The repository answers at its new address, and the old
  address reaches it too.
- **SC-002**: A search of this repository finds zero statements naming
  the family's provider as `gcloud` (its repository, packages or runtime
  word), apart from four kinds: records of history, names of Google's
  command-line tool, the statements that say what cs-image-system's
  extra is still called until its own change, and the fixture runtime's
  name, `gcloud-east1`.
- **SC-003**: A configuration written with the `gcp` runtime word loads,
  validates and runs dry with its emission identical to the `gcloud`
  form's before the rename but for the renamed names; the same
  configuration written with the former word is refused in one line and
  generates nothing (what the line advises: FR-005).
- **SC-004**: The family's first release after the rename, 0.2.4, is
  uploaded, all three `gcp` distributions, by the renamed repository's
  workflow run with no token, and they install from the index; the one upload
  made with a token is the development version that created the three
  projects.
- **SC-005**: This repository's acceptance tests pass after the rename.
- **SC-006**: One dispatched `live` run on the renamed repository passes:
  it signs in to Google Cloud under the new name and validates the
  fixture there, creating nothing; and the federation no longer admits
  the former name.

## Assumptions

- "gcp" is the family's provider name from now on; Google's own service
  names and its command-line tool keep theirs (FR-004).
- Nothing this repository's own work creates depends on a renamed name:
  its tests create no Google Cloud resource (the live one only reads)
  and it holds no state, so no state is migrated here. The reference
  configuration is not this specification's to change (Clarifications),
  and the premise this specification was widened on ("no real google
  resources in play") does not hold there as written: its inventory of
  2026-12-06 holds a
  released image, a disk and a bucket on Google Cloud. Whether they are
  removed first (the reference's specification 001 resets it) or
  carried across the word change is for the reference's own
  specification to say.
- The former names are refused, not kept as aliases: the system has no
  user but the operator before 1.0, and cs-image-system already refuses a
  renamed plugin's former namespace the same way.
- The operator renames the repository on GitHub, creates each new
  distribution's project on the index and gives it its trusted publisher
  (a new project on the index is created by the operator's own upload,
  as cs-image-system's specification 016 found; here that upload is the
  development version of FR-011); the work here prepares and corrects
  everything else, builds what the operator uploads, and says when each
  of the operator's steps is due.
- The operator also changes the Google Cloud federation's admission and
  the service account's binding (FR-013). That both name the repository
  by its name, not by its number, is taken from cs-image-system's
  specification 005's record of 2026-11-20 ("admits
  `infrastructurebuilder/cs-image-system-google-cloud`"); the plan reads
  the provider's condition and the binding before it says what each
  change is.
- Versions move by their third number; the family's packages, the
  system's and the SDK's each move as their own rules say. A new name
  does not start a new line: the `gcp` distributions take the number
  after the former distributions' last (FR-012).
- The local checkout's folder name (`cs-image-system-google-cloud`) and
  the editor workspace are the operator's to rename; documents here name
  the repository, not anyone's folder.
- GitHub's redirect from the old name holds while no new repository takes
  the old name.
- The repository's GitHub default branch (`develop`) and its other
  settings are unchanged by this specification.
