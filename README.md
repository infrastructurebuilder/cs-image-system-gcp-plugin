# cs-image-system-gcp-plugin

The Google Cloud provider family for
[cs-image-system](https://github.com/infrastructurebuilder/cs-image-system-3):
the plugins that make Google Compute Engine a place where images are baked
and instances run, the OpenTofu roots for its instances and storages, and
a Google Cloud Storage state backend. The family moved here, with its
history, from the system's repository, and releases on its own version
line.

## The family

Three distributions, released together under one number:

| Distribution | Import package | Provides | Entry points |
| --- | --- | --- | --- |
| [`cs-image-system-gcp-runtime-plugin`](packages/gcp-runtime-plugin/README.md) | `cs_image_system.gcp_runtime` | the `gcp` runtime type: vendor images resolved by project and family, the `googlecompute` packer source, IAP sessions, the state query and the instance hooks on GCE; the GCP section of the bootstrap; the GCP terraform modules, as package data | `cs_image_system.plugins.runtime`: `gcp`; `cs_image_system.bootstrap`: `gcp`; `cs_image_system.modules`: `modules` |
| [`cs-image-system-gcp-tofu-plugin`](packages/gcp-tofu-plugin/README.md) | `cs_image_system.gcp_tofu_plugin` | the OpenTofu builders: the `tofu-gce` instance builder and the `tf-gcp-pd`, `tf-gcp-filestore` and `tf-gcp-gcs` storage builders | `cs_image_system.plugins.instance`: `gcp-tofu-plugin` |
| [`cs-image-system-gcp-state-plugin`](packages/gcp-state-plugin/README.md) | `cs_image_system.gcp_state_plugin` | the `gcs` state backend | `cs_image_system.plugins.state`: `gcp_state_plugin` |

The OpenTofu plugin depends on the runtime at the family's exact number;
each package depends on the parts of the system's SDK it uses (the
contract, the kit, the Terraform libraries) by range.

Each distribution's namespace, the prefix a configuration may write
before one of its words, is its name without `cs-image-system-` and
`-plugin`: `gcp-runtime`, `gcp-tofu` and `gcp-state`. A word written
qualified (`gcp-runtime/gcp`, `gcp-tofu/tofu-gce`, `gcp-state/gcs`) works
as the bare word does.

**Renamed on 2026-12-04, from release 0.2.3** (cs-image-system-3
specification 016), so that the family's three names all begin with
`gcloud`:

| Before | From 0.2.3 |
| --- | --- |
| `cs-image-system-tf-gcp-plugin`, import `cs_image_system.tf_gcp_plugin`, namespace `tf-gcp` | `cs-image-system-gcloud-tofu-plugin`, import `cs_image_system.gcloud_tofu_plugin`, namespace `gcloud-tofu` |
| `cs-image-system-gcs-state-plugin`, import `cs_image_system.gcs_state_plugin`, namespace `gcs-state` | `cs-image-system-gcloud-state-plugin`, import `cs_image_system.gcloud_state_plugin`, namespace `gcloud-state` |

The old projects keep their last versions on the index and take no
further release. The type words a configuration writes bare (`tofu-gce`,
`tf-gcp`, `tf-gcp-pd`, `tf-gcp-filestore`, `tf-gcp-gcs`, `gcs`) did not
change; only a word written qualified takes the new namespace. An
environment upgraded in place is reinstalled, or has the two old names
uninstalled, so that two installed plugins do not register the same words.

**Renamed again, from release 0.2.4** (this repository's specification
002, of 2026-12-06), so that the family says `gcp` at every level that
names the provider, as the AWS family says `aws`:

| What | To 0.2.3 | From 0.2.4 |
| --- | --- | --- |
| the repository | `infrastructurebuilder/cs-image-system-google-cloud` | `infrastructurebuilder/cs-image-system-gcp-plugin` (the former address redirects) |
| the distributions | `cs-image-system-gcloud-runtime-plugin`, `cs-image-system-gcloud-tofu-plugin`, `cs-image-system-gcloud-state-plugin` | `cs-image-system-gcp-runtime-plugin`, `cs-image-system-gcp-tofu-plugin`, `cs-image-system-gcp-state-plugin` |
| the import packages | `cs_image_system.gcloud_runtime`, `cs_image_system.gcloud_tofu_plugin`, `cs_image_system.gcloud_state_plugin` | `cs_image_system.gcp_runtime`, `cs_image_system.gcp_tofu_plugin`, `cs_image_system.gcp_state_plugin` |
| the namespaces | `gcloud-runtime`, `gcloud-tofu`, `gcloud-state` | `gcp-runtime`, `gcp-tofu`, `gcp-state` |
| the runtime's type word | `gcloud` | `gcp` |

The former projects keep their releases on the index, the last of them
0.2.3, and take no further release. The words that name Google Cloud's
services (`tofu-gce`, `tf-gcp`, `tf-gcp-pd`, `tf-gcp-filestore`,
`tf-gcp-gcs`, `gcs`) did not change, and neither did what a configuration
emits. `gcloud` still names Google's command-line tool wherever it is
written: the executable a configuration declares, and every command the
family runs with it. "Installing", below, says what a configuration
rewrites.

## Installing

From release 0.2.4 the family is installed by its three distributions'
names, beside a release of the system installed without its `gcloud`
extra. Until 1.0 every release of the system and of the family is on
TestPyPI alone, so the install reads TestPyPI first and PyPI for every
third-party name:

```sh
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python \
  --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ \
  --index-strategy unsafe-first-match \
  'cs-image-system==<the system's release>' \
  'cs-image-system-gcp-runtime-plugin==<the family's release>' \
  'cs-image-system-gcp-tofu-plugin==<the family's release>' \
  'cs-image-system-gcp-state-plugin==<the family's release>'
```

The extra that installs the family with the system is cs-image-system's
own, and that repository changes it by its own specification. Until its
release that does, the extra is still called `gcloud`, and it installs
the former distributions (`cs-image-system-gcloud-*`), at 0.2.3: nothing
the family releases from 0.2.4 on reaches an installation made through
it. From that later release of the system the extra names the three
`gcp` distributions by a range on their releases, and the family is
installed through it again, by the form the system's operations guide
gives:
[OPERATIONS.md, "Installing a release"](https://github.com/infrastructurebuilder/cs-image-system-3/blob/develop/docs/OPERATIONS.md#installing-a-release).

### What a configuration rewrites

A configuration written for 0.2.3 or earlier changes in four places and
nowhere else:

| In a configuration | Former | New |
| --- | --- | --- |
| a Google Cloud runtime's `type:` (`cfg/runtime-builders.yml`) | `gcloud`, or `gcloud-runtime/gcloud` | `gcp`, or `gcp-runtime/gcp` |
| a qualified instance or storage word | `gcloud-tofu/<word>` | `gcp-tofu/<word>` |
| a qualified state backend word | `gcloud-state/gcs` | `gcp-state/gcs` |
| a tree's own image-source block for the runtime (`cfg/image-sources*.yml`) | the key `gcloud:` | the key `gcp:` |

A bare service word, a runtime's name (one called `gcloud-east1` keeps
it) and the `gcloud` executable in `cfg/executables.yml` stay as written.

A former word is not kept as an alias. A runtime written `type: gcloud`,
or a word written in a former namespace, is refused when the
configuration is loaded, as one configuration error, and nothing is
generated; a tree's image-source block still keyed `gcloud:` is named by
`validate` as one no installed runtime reads. The refusal is the
system's own line, and what it says depends on the word and on what is
installed:

- A word in a former namespace whose own word did not change
  (`gcloud-tofu/tofu-gce`, `gcloud-state/gcs`, `gcloud-runtime/gcp`) is
  refused naming the installed form (`gcp-tofu/tofu-gce`) and the bare
  word.
- `type: gcloud` (or `gcloud-runtime/gcloud`), in an installation of the
  system as above, is refused by a line that says to install the
  `gcloud` extra: cs-image-system's table of every provider's extra
  still maps the word, until that repository's own change. **Do not
  follow that line.** It installs the former distributions beside the
  new ones. Write `type: gcp`.
- The same word in an environment without that table (this repository's
  own, where a plugin author works) is refused naming the runtime words
  that are registered, `gcp` among them.

The former and the new distributions are not installed together. Remove
the former first (`uv pip uninstall cs-image-system-gcloud-runtime-plugin
cs-image-system-gcloud-tofu-plugin cs-image-system-gcloud-state-plugin`),
or install the system without its `gcloud` extra, as above.

## Building and testing

The [`Justfile`](Justfile) is the one entry point; `just --list` names
every target.

```sh
just init         # once, idempotent: the environment exactly as uv.lock has it
just test         # lint, the type check, each package's surface check, the unit and pipeline tests and the golden
just full-test    # `test`, then the packages' own tests at the low end of the SDK ranges, in a fresh environment
```

The family's floor on the system is the lower bound of the ranges on the
system's packages in the root [pyproject.toml](pyproject.toml). After a
system release, moving the floor to it is an edit of those ranges, then
`just lock`. TestPyPI lists a release minutes before it can install it, so
the recipes wait, ten minutes at most each, until what they need can be
installed, asked of `uv` itself twice in a row
([scripts/installable](scripts/installable)):

- `just lock` waits for the floors, then locks.
- `just init` (which CI runs) waits for every version `uv.lock` takes
  from TestPyPI (what it installs; the lock already meets the floors),
  then installs the lock.
- `just lock-upgrade` waits for the newest release each of the manifest's
  ranges allows (the ranges as written, so one TestPyPI lists but does
  not yet serve is waited for), upgrades the lock, then waits for every
  version the new lock takes from TestPyPI; at that last bound it says
  `uv.lock` is already rewritten. It does not wait for the floors: an
  upgrade installs none of them. A release
  TestPyPI has not listed at all is not waited for, since nothing says it
  exists: the upgrade may keep an older one, and a later
  `just lock-upgrade` picks it up.

After a release, `just published <version>` waits for the family's own
three (below). Nothing is rerun by hand for TestPyPI's lag.

Everything of the system the family needs comes from the package index
by range: the SDK as the packages' dependencies, and the command line
with its test kit and the core plugins the fixture declares as the
workspace's `dev` group ([pyproject.toml](pyproject.toml)). Nothing here
reads another repository's checkout.

The tests run under the test kit's strict session: a run that collects
nothing or skips anything fails. The pipeline tests
([tests/pipeline](tests/pipeline)) drive stubbed runs over the family's
own fixture ([tests/fixture](tests/fixture)) and compare the emission
with its golden ([tests/golden](tests/golden)). After an intended change
to the emission, `just golden-regen` rewrites the golden; read every
rewritten file before committing it.

`just test-live` runs the tests that need a Google Cloud session. It is
never part of `test` or `full-test`; without a session its tests fail
rather than skip, and whatever they stand up in the project they tear
down.

## Releasing

```sh
just release <part>                 # full-test, then a commit and the tag v<version>
git push origin HEAD v<version>     # the tag's push publishes the three
just published <version>            # waits until the three can be installed
```

`<part>` is `major`, `minor` or `patch`, which gives the next final
version, or a version written out: a final (`0.2.5`), or a development
version (`0.2.5.dev1`), which is taken only when written out. The release
moves the family's one number in the three manifests, refuses a version
either index ever held for any of them, runs `full-test`, builds, then
commits and tags `v<version>`. `yes` as a third argument is the dry form:
the plan, with nothing changed.

Pushing the tag publishes the release: the `Publish` workflow uploads the
three to TestPyPI (alone until 1.0: PyPI keeps its last versions), by trusted
publishing, so no upload token is stored anywhere. `just published
<version>` then waits, an hour at most, until the three can be installed
from TestPyPI, and says so. [docs/RELEASING.md](docs/RELEASING.md) says how that trust is set up on
each index and in the repository, how a project new to the index is
created (a development version first, then one upload with an Owner's
token, typed and stored nowhere), and what a fork must change to publish
under names of its own.

## Documents

- [docs/CONFIGURATION.md](docs/CONFIGURATION.md): the fields of the
  `gcp` runtime and the `gcs` state backend, the one source for them.
- [docs/RELEASING.md](docs/RELEASING.md): how a release is cut and
  published, setting up trusted publishing, creating a project new to the
  index, and releasing a fork.
- The package READMEs, linked in the table above: each package in depth,
  from what it registers to how it fails.
- The system's documents for everything else: the
  [operations guide](https://github.com/infrastructurebuilder/cs-image-system-3/blob/develop/docs/OPERATIONS.md),
  the rest of the
  [configuration reference](https://github.com/infrastructurebuilder/cs-image-system-3/blob/develop/docs/CONFIGURATION.md),
  and how a provider depends on the SDK
  ([WRITING_A_PROVIDER.md](https://github.com/infrastructurebuilder/cs-image-system-3/blob/develop/docs/WRITING_A_PROVIDER.md#how-it-depends-on-the-sdk)).

## Licence

Apache-2.0 ([LICENSE](LICENSE)). Every file carries an SPDX header or is
declared in [REUSE.toml](REUSE.toml); `just lint` runs `reuse lint`.
