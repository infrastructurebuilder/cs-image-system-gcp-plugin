# Releasing the Google Cloud family

A release of the family's three distributions, under its one number, takes
three commands and no secret:

```sh
just release <part|version>         # full-test, then a commit and the tag v<version>
git push origin HEAD v<version>     # the tag's push publishes the three
just published <version>            # waits until the three can be installed
```

The first runs on the operator's machine. It checks that the version is new
on both indexes for all three, waits until the system's releases the
family's floors name can be installed from TestPyPI, runs `just full-test`,
builds, commits if anything changed, and tags. The second hands the tag to
GitHub, and the `Publish` workflow
([.github/workflows/publish.yml](../.github/workflows/publish.yml)) uploads
the three builds to TestPyPI. The third waits, an hour at most, until the
three at the new version can be installed from TestPyPI, and only then
says the release is published; the system's next lock or take of them can
follow at once.

`<part|version>` is one of three things. A part (`major`, `minor`,
`patch`) gives the next final version. A final version may be written
out (`0.2.5`). A **development version** may be written out too
(`0.2.5.dev1`, numbered from 1), and is taken only so: a part never
opens one. The family releases finals; a development version is cut
once, before the first release of a name the index has never held ("A
project new to the index", below). The final that follows a
development version is written out as well (`just release 0.2.5`),
since `patch` from `0.2.5.dev1` gives `0.2.6`. Any other word is
refused, with nothing changed.

**TestPyPI lists a release minutes before it can install it.** Its pages
are cached, and one cache node answers ahead of another. So whatever
here asks TestPyPI for something just published first waits until it is
*installable*: [scripts/installable](../scripts/installable) asks `uv`
itself, afresh and installing nothing, every 30 seconds, until it says yes
twice in a row, saying what it waits for, and stops at its bound naming the
package and the installer's reason. What each waits for:

- `just release`: the floors (the root manifest's lower bounds on the
  system's packages), 10 minutes at most, before it bumps or locks.
- `just published <version>`: the family's three at the version, an hour.
- `just lock`: the floors, 10 minutes, then it locks.
- `just init` (which CI runs, and `just release` before anything): every
  version `uv.lock` takes from TestPyPI, each asked alone, 10 minutes,
  then it installs the lock (the lock already meets the floors).
- `just lock-upgrade`: the newest release each of the manifest's ranges
  allows (the ranges as written, each asked alone, so a release TestPyPI
  lists but does not yet serve is waited for); then, after it upgrades
  the lock, every version the new lock takes from TestPyPI; 10 minutes
  each. At that last bound it says `uv.lock` is already rewritten. It
  does not wait for the floors: an upgrade installs none of them. A release TestPyPI has not listed at all is not
  waited for, since nothing says it exists: the upgrade may keep an older
  one, and a later `just lock-upgrade` picks it up.

None of them is rerun by hand for TestPyPI's lag, and nothing retries a
push, a tag, an upload or a commit.

**Until 1.0 every release goes to TestPyPI alone**, by the operator's
standing decision (cs-image-system-3 specification 013): `just release`
refuses `pypi` with exit 2, the `Publish` workflow has no PyPI job, and
PyPI keeps its last versions, which are under the names the family had
before its release 0.2.4 (the [README](../README.md#the-family) keeps
that record). None of the three names below exists on PyPI yet: at 1.0
each is created there as "A project new to the index" says and given
its publisher as in "1. On PyPI". The repository's `pypi` environment
stays set up for it.

The decision is lifted at 1.0 by one named change here, reviewed as
one: `scripts/release` gives up its refusal of `pypi` (`Declined`);
`.github/workflows/publish.yml` gains a `pypi` job after its
`testpypi` job, in the `pypi` environment; and the system's names go
back to PyPI, the `testpypi` sources in `pyproject.toml`'s
`[tool.uv.sources]` and the `index-pins` group removed, then
`uv lock` (`tests/tooling/test_index_pins.py` goes with them). The
system's operations guide says the same for all three repositories
([OPERATIONS.md, "Releasing until 1.0"](https://github.com/infrastructurebuilder/cs-image-system-3/blob/develop/docs/OPERATIONS.md#releasing-until-10)).

No upload token is involved, except at a project's first upload ("A
project new to the index", below). The workflow uses **trusted
publishing**: each index has been told to accept uploads for each of the
three projects from one GitHub repository, one workflow file and one
GitHub environment. The workflow proves it is that workflow with a
short-lived token GitHub issues to the job, so there is no long-lived
token to store, leak or rotate. This page says how that trust is set
up, so it can be set up again: by a new maintainer, after a repository
move, or by someone who forks this repository.

`just release 0.2.1 test yes` is the dry form: it says what it would do and
changes nothing.

## How the release decides where to upload

- **No token in the environment (the usual case):** the script uploads
  nothing. It tags, and the tag's push publishes.
- **A token in the environment** (`UV_PUBLISH_TOKEN`, or
  `TEST_PYPI_TOKEN`): the script uploads to the index
  named itself, before tagging. The workflow still runs on the tag's push,
  finds those files already on the index and skips them (`uv publish
  --index` checks the index it publishes to), and uploads only what is
  missing.

Either way, a version either index has ever listed for any of the three is
refused before anything changes. An index never takes a second build under
a version it held, even a deleted one, so a version is never cut twice.

## Setting up trusted publishing

This is done once per project and per index, by someone who is an
**Owner** of the projects on that index. It needs no change to the
repository: the workflow is already written for it.

**Names, not to be mixed up.** The projects on each index are named after
the packages: **`cs-image-system-gcp-runtime-plugin`**,
**`cs-image-system-gcp-tofu-plugin`** and **`cs-image-system-gcp-state-plugin`**
(each at `https://pypi.org/project/<name>/` and
`https://test.pypi.org/project/<name>/`, once the index holds it). The
repository on GitHub is **`cs-image-system-gcp-plugin`**. There is no
index project called `cs-image-system-gcp-plugin`. Each project is where
a publisher is added; the repository's name is what the publisher form
asks for.

| Name | What it is | Where it is used below |
| --- | --- | --- |
| `cs-image-system-gcp-runtime-plugin`, `cs-image-system-gcp-tofu-plugin`, `cs-image-system-gcp-state-plugin` | the three projects on PyPI and TestPyPI (`[project] name` in each `packages/*/pyproject.toml`) | the projects you open to add a publisher, one each |
| `cs-image-system-gcp-plugin` | the GitHub repository, under the owner `infrastructurebuilder` | the form's **Repository name** field |

These are the family's names from its release 0.2.4. The projects it
published under before keep their last release, 0.2.3, and nothing is
published to them again; the [README](../README.md#the-family) names
them.

If one of the three is not under **Your projects**, either the account
signed in is not one of its owners, and its publisher is added from an
account that is, or the index has never held the project. A project the
index has never held (on TestPyPI, all three until the development
version that goes before 0.2.4; on PyPI, all three until 1.0) is
created first, by an upload with a token, and given its publisher after
("A project new to the index", below).

### 1. On PyPI

1. Sign in to [pypi.org](https://pypi.org) as an Owner of the three
   projects.
2. Open **Your projects**, find `cs-image-system-gcp-runtime-plugin`
   (not `cs-image-system-gcp-plugin`, which is the repository), and
   choose **Manage**.
3. Choose **Publishing** in the project's menu.
4. Under **Add a new publisher**, choose the **GitHub** tab and fill in:

   | Field | Value |
   | --- | --- |
   | Owner | `infrastructurebuilder` |
   | Repository name | `cs-image-system-gcp-plugin` (the GitHub repository, not a project) |
   | Workflow name | `publish.yml` |
   | Environment name | `pypi` |

5. Choose **Add**. The publisher is listed under the project's publishers.
6. Do steps 2 to 5 again for `cs-image-system-gcp-tofu-plugin` and for
   `cs-image-system-gcp-state-plugin`, with the same four values. Each
   project needs its own publisher: an upload for a project without one is
   refused.

### 2. On TestPyPI

TestPyPI is a separate site with its own accounts and its own trust. Do the
same at [test.pypi.org](https://test.pypi.org), for the same three
projects, with one difference:

| Field | Value |
| --- | --- |
| Environment name | `testpypi` |

The owner, repository name and workflow name are the same as for PyPI.

### 3. On GitHub

The environment names above must exist in the repository, because the index
checks the environment the job ran in.

1. In the repository on GitHub, open **Settings**, then **Environments**.
2. Choose **New environment**, name it `testpypi`, and choose **Configure
   environment**.
3. Do the same for `pypi`.
4. Optional, and recommended for `pypi`:
   - **Required reviewers**: name yourself, so every PyPI upload waits for
     your approval in the workflow run, after TestPyPI has taken it.
   - **Deployment branches and tags**: choose **Selected branches and tags**
     and add the tag rule `v*`, so only a release tag can use the
     environment.

Neither environment needs a secret.

### 4. Check it

Push a tag for a version that is new on both indexes, then watch the run:

```sh
GH_PAGER=cat gh run list --repo infrastructurebuilder/cs-image-system-gcp-plugin --workflow publish.yml --limit 1
```

The `testpypi` job publishes; until 1.0 there is no `pypi` job.
A job that fails with `invalid-publisher` names the
claim the index did not recognise; compare it with the four fields above. A
repository, workflow file or environment that was renamed needs its
publisher entries changed to match.

## A project new to the index

*Corrected 2026-12-04.* This page said a **pending publisher** (one
registered from **Your account**, then **Publishing**, before the project
exists) lets the tag's `Publish` run create a new project. The Google
Cloud family's 0.2.3 release, the first of
`cs-image-system-gcloud-tofu-plugin` and
`cs-image-system-gcloud-state-plugin` on TestPyPI, showed that it does
not here:

- The `Publish` job makes **one** trusted-publishing exchange for all its
  uploads. The index matches it to the existing project's publisher
  (`cs-image-system-gcloud-runtime-plugin`'s: the same repository, workflow
  and environment), never to a pending one, and only a pending publisher
  may create a project. So a run that also publishes an existing project
  cannot create a new one: the new project's upload is refused with
  `400 Non-user identities cannot create new projects`.
- TestPyPI also holds only **one** pending publisher per configuration
  (owner, repository, workflow, environment) until its project exists, so
  a second new project cannot be given one with the same four values.

So a project new to the index is created by an Owner, with a token.
And the release that needs the project is not the run that meets the
refusal: a **development version** goes first, so that the release
itself is published by its tag's push with no token, like any other.
This is the order of the family's 0.2.4, the first release under its
`gcp` names, when the index held none of the three (this repository's
specification 002):

1. Cut a development version, written out, and push its tag:

   ```sh
   just release <X.Y.Z>.dev1
   git push origin HEAD v<X.Y.Z>.dev1
   ```

   `just release` is run here with **no upload token in its
   environment**: its first line must say `published by the tag's push`.
   Where the shell holds one, take it out for the command:
   `env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release <X.Y.Z>.dev1`.
   With a token the script would upload its own local build before the
   tag ("How the release decides where to upload"). The workflow's build
   of the same version may differ from the local one, an index takes no
   second file under one name, and the version could not be cut again.
2. The tag's `Publish` run builds the three, and its `testpypi` job
   fails. That is expected. Where every name is new, no project names
   the repository as its publisher, so the job's one exchange is
   refused and nothing is uploaded. Where the index already holds some
   of the projects, the job uploads those and stops at the new one, as
   the correction above says.
3. Upload the new projects' first files from that run's own build (its
   `dist` artifact, so the rerun in step 5 finds the very files it
   built), with the Owner's TestPyPI token. The token is typed at a
   prompt that does not show it, for that one upload; it is in no file,
   no shell history and no secret, and the line that used it unsets it:

   ```sh
   D=$(mktemp -d)
   GH_PAGER=cat gh run download <run-id> --name dist --dir "$D" --repo infrastructurebuilder/cs-image-system-gcp-plugin
   printf 'TestPyPI token (not shown): '; read -rs UV_PUBLISH_TOKEN; echo
   UV_PUBLISH_TOKEN="$UV_PUBLISH_TOKEN" uv publish --index testpypi "$D"/<new_project>-<version>[-.]*; unset UV_PUBLISH_TOKEN
   ```

   The files' names spell the project with underscores, for example
   `cs_image_system_gcp_state_plugin-0.2.4.dev1-py3-none-any.whl`; where
   every name is new, `"$D"/*<version>*` is all of them. The upload
   creates each project, with the token's account as its owner. An index
   limits how many projects one account creates in a day: if it refuses
   one, the others stay, and this step is finished on a later day,
   before step 4 for that project.
4. Give each new project its trusted publisher (its **Manage**,
   **Publishing**, **Add a new publisher**, the four values in "Setting up
   trusted publishing" above), and remove any pending publisher left for
   it.
5. Rerun the `Publish` run's failed job:

   ```sh
   GH_PAGER=cat gh run rerun <run-id> --failed --repo infrastructurebuilder/cs-image-system-gcp-plugin
   ```

   It finds every file already on the index and passes, which proves the
   repository may publish each project before the release that needs it.
   If it fails with `403 ... OIDC scoped token is not valid for project`,
   the index's pages have not yet caught up with the token's upload; wait
   a minute and rerun it again.
6. `just published <X.Y.Z>.dev1` waits until all three can be installed
   at the development version. It asks for the version exactly; a
   development version sorts before its release, so an installation that
   asks for a release never takes it.
7. Then the release, written out, and not before step 5's run is green
   for every project:

   ```sh
   just release <X.Y.Z>
   git push origin HEAD v<X.Y.Z>
   just published <X.Y.Z>
   ```

   The workflow uploads the three with no token. From then on each
   project publishes on the tag's push like any other.

The steps above are written for TestPyPI. On PyPI (at 1.0, for all
three names) they are the same with a PyPI token, `--index pypi` and
the `pypi` environment.

## If you fork this repository

A fork can build and test everything as it is: CI needs no secret. It cannot
publish under these projects' names, which belong to the upstream projects'
owners on both indexes. The `Publish` workflow therefore runs only in the
upstream repository (the `if: github.repository == ...` line of its `build`
job), so a fork's tag push does nothing until the fork makes it its own.

To release a fork under names of its own:

1. **Choose three new distribution names** and write them in each
   `packages/*/pyproject.toml` (`[project] name`), in the OpenTofu plugin's
   exact pin on the runtime (`packages/gcp-tofu-plugin/pyproject.toml`, and
   the `[[tool.bumpversion.files]]` entry for it in the root
   `pyproject.toml`), and in `NAMES` in [scripts/release](../scripts/release).
   - A name decides its package's **namespace**: the qualified form of its
     words. Today they are `gcp-runtime`, `gcp-tofu` and `gcp-state`, so a
     tree may write `gcp-runtime/gcp`. New names give new namespaces,
     and a tree that wrote the old qualified words must write the new ones
     (`tests/pipeline/test_qualified_words.py` names them). Bare words
     (`gcp`) are unaffected.
   - The system's own extra for Google Cloud installs a family by the
     names that extra holds, never a fork's (the
     [README's "Installing"](../README.md#installing) says what the extra
     is called and what it installs). A fork's family is installed by its
     own names instead, beside the system, in that section's install
     form with the fork's three names in place of the family's.
2. **Point the workflow at the fork**: change the repository named in the
   `if:` line of `.github/workflows/publish.yml` to `<you>/<your-repo>`, and
   the package whose version the tag is checked against if you renamed its
   directory.
3. **Create each project, then give it its publisher.** Every name is new
   to the index, and TestPyPI holds one pending publisher per
   configuration (owner, repository, workflow, environment), so a pending
   publisher cannot be registered for all three with the same four values,
   and the `Publish` run cannot create them all (*corrected 2026-12-04*;
   "A project new to the index" above). So the first release (step 5)
   follows that section's order: a development version first, whose run
   fails as expected; then each project's first files uploaded from that
   run's build with your own account's token, which creates each project
   with you as its owner. Then give each its trusted publisher from the
   project's **Publishing** page: your GitHub owner and repository,
   `publish.yml`, and `testpypi` (`pypi` on pypi.org, at 1.0), and rerun
   the failed job. Later releases publish on the tag's push.
4. **Create the `testpypi` and `pypi` environments** in your repository, as
   in step 3 above.
5. **Release**: the seven steps of "A project new to the index" above,
   from `just release <X.Y.Z>.dev1` to `just published <X.Y.Z>`. Every
   release after it is `just release <part|version>`, then the push of
   the tag.

If you would rather upload with a token than set up trusted publishing,
export it as `UV_PUBLISH_TOKEN` (or `PYPI_TOKEN` / `TEST_PYPI_TOKEN`) when you
run `just release`. The script then uploads from your machine, and the
workflow, once pointed at your fork, only checks what is already there.
