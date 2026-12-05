# Contract: `scripts/installable` and the recipes that wait

## `scripts/installable <requirement>...`

Asks `uv`, afresh and installing nothing, whether the requirements
resolve from the release's index form.

| Exit | Means | Printed |
| --- | --- | --- |
| 0 | installable | nothing |
| 1 | not yet (the resolver's no; a listed file not yet served) | `installable: not yet: <the installer's reason>` |
| 2 | TestPyPI did not answer | `installable: TestPyPI did not answer: <the last lines>` |
| 3 | uv refused the question (not the race): a requirement it cannot parse, a flag it lacks; or the script asked wrongly | `installable: refused: <the reason>` |

*Amended 2026-12-04 (converge):* a version that does not exist and a
range no version meets are not exit 3: uv words them as it words
TestPyPI's lag ("No solution found"), so they are exit 1, waited on to
the bound and then reported with the installer's reason, as
cs-image-system's `index-knows` does.

## `scripts/installable --wait <minutes> <requirement>...`

Asks every 30 seconds until two yes answers in a row: exit 0, saying
what it waited for. A line each time the reason changes. At the bound:
exit 1, the last reason (or that TestPyPI did not answer), and that
nothing changed. On a refusal: exit 3 at once.

*Added 2026-12-04 (converge, T026):* `--wait <minutes> --wrote <file>`
is for a caller that has already changed something: at the bound the
line names `<file>` as already written instead of saying nothing
changed. `just lock-upgrade` passes `--wrote uv.lock` to its second
wait.

## `--floors`, `--ranges`, `--locked` and `--no-deps` (`--locked` added 2026-12-04, converge T023; `--ranges`, T028)

`--floors` prints the root manifest's lower bounds on `cs-image-system-*`,
each `<name>==<floor>`; `--ranges` the same requirements as written,
without extras or markers, each `<name>>=<floor>,<...>`. `--locked` prints `uv.lock`'s packages whose
source is the TestPyPI index, each `<name>==<locked version>`. `--no-deps`
before the requirements (in the question or after `--wait <minutes>`)
asks for them alone, not what they depend on; the lock's versions are
asked so.

## The recipes

| Recipe | Waits for | Bound | Then |
| --- | --- | --- | --- |
| `just lock` (new) | the root manifest's floors, `<name>==<floor>` | 10 min | `uv lock` |
| `just lock-upgrade` | the ranges as written (`--ranges`, `--no-deps`: the newest each allows, T028), not the floors (the operator's decision, 2026-12-04: an upgrade installs none of them); then, after `uv lock --upgrade`, the lock's TestPyPI versions (`--locked`, `--no-deps`) | 10 min each | the new lock stands; at the last wait's bound the recipe fails, its last line naming `uv.lock` as already written (T026) (a release TestPyPI has not listed at all is not waited for, so an older one may be kept) |
| `just init` | the lock's TestPyPI versions (`--locked`, `--no-deps`), not the floors (the operator's decision, 2026-12-04: the lock already meets them) | 10 min | `uv sync --locked --all-extras` |
| `just release` | the root manifest's floors (`--floors`), before its bump and its `uv lock` (corrected 2026-12-04, T027: not "the same" as `init`, which waits for the lock's versions) | 10 min | as today, up to the tag; its last line names `just published <version>` |
| `just published <version>` (new) | the three packages `==<version>` | 60 min | "published and installable", or at the bound "tagged and pushed; <package> not yet installable" |

Nothing retries a push, a tag, an upload or a commit.
