# Specifications

Work on the Google Cloud family is specified here with Spec Kit, under
the [constitution](../.specify/memory/constitution.md). A specification
says what changes and why, for a named user, names the cs-image-system
[GOALS.md](https://github.com/infrastructurebuilder/cs-image-system-3/blob/develop/GOALS.md)
requirement it advances (or says it advances none and why), and ends in
an acceptance that a command or a CI job can pass or fail. The family as
it arrived from cs-image-system-3 (specification 005 there), and as
later specifications there changed it (006, 009, 016), is not specified
here; its golden and its tests describe it.

Each specification is one directory: `spec.md` says what and why,
`plan.md` how, and `tasks.md` the steps, each ticked when it is done and
recorded with its evidence. A specification is **complete** only when
the constitution's definition of done holds (Development Workflow: every
task checked and recorded, `/speckit-converge` run after the last
implementation, its quickstart walked, its branch squash-merged, its
release published with every run it started green when its plan names
one, and its status line saying so); until then a merged one is
**merged**.

**Converged** is ✅ when the last `/speckit-converge` run on the
specification appended no task, and ❌ when it appended tasks or has
never been run. **Last converge check** is the date of that run, or
`never`. A ❌ whose appended tasks are all done still meets the
definition of done; the mark says only what the last run found.

| # | Spec | Converged | Serves | Ends in | State | Needs first | Branch | Tasks | Released in | Last converge check |
| ---: | --- | --- | --- | --- | --- | --- | --- | ---: | --- | --- |
| 1 | [001 The family's commands wait until what was just published can be installed](001-installable-rule/spec.md) | ❌ | the operator who releases; a plugin author whose CI runs on those pushes | the family's next floor move and release passing with no rerun, the release saying published only once its three packages install | **complete 2026-12-05** ([tasks](001-installable-rule/tasks.md), 28 of 28): merged (`5d90678`); two converge runs, their tasks done; no release applies | the Spec Kit setup (merged, `9981fcd`) | `feature/001-installable-rule` | 28 |  | 2026-12-04 |
| 2 | [002 The Google Cloud family is named gcp: its repository, its packages and its provider word](002-rename-repository/spec.md) | ❌ | a plugin author; operators and an adopting team; the operator who releases | the family `gcp` in its own repository (its address, distributions, import packages, namespaces and runtime word), the former words refused, and its first `gcp` release publishing with no stored token and installing; cs-image-system's extra and the reference configuration's `type: gcp` are those repositories' own specifications | **complete**, 2026-12-06: merged (`f0397a1`), released in 0.2.4, 54 of 54 tasks ([tasks](002-rename-repository/tasks.md)): implemented on its branch, the tests first and seen to fail, the tree renamed, the golden unmoved, `just full-test` passing with 221 tests; its converge run appended two tasks, done; squash-merged the same day, the branch kept, `develop`'s CI passing and nothing published; the repository renamed on GitHub and the federation admitting the new name, both by the operator the same day, and one `live` run passing from the new name. 0.2.4.dev1 is published and installable, the three projects created by the operator's one token upload and publishing through their trusted publishers; 0.2.4 published by the workflow with no token, every run green; the quickstart walked to its end. cs-image-system's extra and the reference's `type: gcp` are those repositories' own specifications. Tasks ready and planned ([plan](002-rename-repository/plan.md)) and clarified the same day (seven questions in two sessions); drafted and widened to rename `gcloud` to `gcp` the same day | nothing | `feature/002-rename-repository` | 54 | 0.2.4 | 2026-12-06 |

## The order, and what stands beside the specifications

The rows are in the order the specifications were built, or are to be.
The repository adopted Spec Kit on 2026-12-04; before that, the family's
work was specified in
[cs-image-system-3](https://github.com/infrastructurebuilder/cs-image-system-3)
(its specifications 005, which brought the family here, 006, 009 and
016). The family is one of the system's plugins released from a
repository of its own, beside the AWS family and the Okta plugin, whose
repositories are being renamed the same way.

## Working on a specification

`/speckit-specify`, then `/speckit-clarify` to settle open points,
`/speckit-plan`, `/speckit-tasks`, `/speckit-implement`, then
`/speckit-converge`. One feature branch per specification,
`feature/<name>` from `develop`.
