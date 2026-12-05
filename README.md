# cs-image-system-google-cloud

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
| [`cs-image-system-gcloud-runtime-plugin`](packages/gcloud-runtime-plugin/README.md) | `cs_image_system.gcloud_runtime` | the `gcloud` runtime type: vendor images resolved by project and family, the `googlecompute` packer source, IAP sessions, the state query and the instance hooks on GCE; the GCP section of the bootstrap; the GCP terraform modules, as package data | `cs_image_system.plugins.runtime`: `gcloud`; `cs_image_system.bootstrap`: `gcp`; `cs_image_system.modules`: `modules` |
| [`cs-image-system-gcloud-tofu-plugin`](packages/gcloud-tofu-plugin/README.md) | `cs_image_system.gcloud_tofu_plugin` | the OpenTofu builders: the `tofu-gce` instance builder and the `tf-gcp-pd`, `tf-gcp-filestore` and `tf-gcp-gcs` storage builders | `cs_image_system.plugins.instance`: `gcloud-tofu-plugin` |
| [`cs-image-system-gcloud-state-plugin`](packages/gcloud-state-plugin/README.md) | `cs_image_system.gcloud_state_plugin` | the `gcs` state backend | `cs_image_system.plugins.state`: `gcloud_state_plugin` |

The OpenTofu plugin depends on the runtime at the family's exact number;
each package depends on the parts of the system's SDK it uses (the
contract, the kit, the Terraform libraries) by range.

Each distribution's namespace, the prefix a configuration may write
before one of its words, is its name without `cs-image-system-` and
`-plugin`: `gcloud-runtime`, `gcloud-tofu` and `gcloud-state`. A word
written qualified (`gcloud-tofu/tofu-gce`, `gcloud-state/gcs`) works as
the bare word does.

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

## Installing

An operator installs the family through the system's own `gcloud` extra:

```sh
uv tool install 'cs-image-system[gcloud]'
```

In the system's tree the extra names the family's three distributions by
a range on their releases; each release of the system pins them exactly,
at the family's newest TestPyPI release inside that range, so a new
release of the family reaches an install with the system's next release.
The system's operations guide states the install once, with every
provider's extra:
[OPERATIONS.md, "Installing a release"](https://github.com/infrastructurebuilder/cs-image-system-3/blob/develop/docs/OPERATIONS.md#installing-a-release).

## Building and testing

The [`Justfile`](Justfile) is the one entry point; `just --list` names
every target.

```sh
just init         # once, idempotent: the environment exactly as uv.lock has it
just test         # lint, the type check, each package's surface check, the unit and pipeline tests and the golden
just full-test    # `test`, then the low end of the SDK ranges and the Google Cloud starters rendered, validated and dry-run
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

`<part>` is `major`, `minor`, `patch` or an explicit version. The release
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
created (by one upload with an Owner's token, typed and stored nowhere),
and what a fork must change to publish under names of its own.

## Documents

- [docs/CONFIGURATION.md](docs/CONFIGURATION.md): the fields of the
  `gcloud` runtime and the `gcs` state backend, the one source for them.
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
