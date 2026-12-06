# Contract: the family's names, and what a former one gets

What an operator, an adopting team, a plugin author and cs-image-system
may rely on once this specification's release (0.2.4) is out.

## The names

| What | Former | New |
| --- | --- | --- |
| the repository | `infrastructurebuilder/cs-image-system-google-cloud` | `infrastructurebuilder/cs-image-system-gcp-plugin` (the former address redirects) |
| the distributions | `cs-image-system-gcloud-runtime-plugin`, `cs-image-system-gcloud-tofu-plugin`, `cs-image-system-gcloud-state-plugin` | `cs-image-system-gcp-runtime-plugin`, `cs-image-system-gcp-tofu-plugin`, `cs-image-system-gcp-state-plugin` |
| their directories here | `packages/gcloud-{runtime,tofu,state}-plugin` | `packages/gcp-{runtime,tofu,state}-plugin` |
| the import packages | `cs_image_system.gcloud_runtime`, `cs_image_system.gcloud_tofu_plugin`, `cs_image_system.gcloud_state_plugin` | `cs_image_system.gcp_runtime`, `cs_image_system.gcp_tofu_plugin`, `cs_image_system.gcp_state_plugin` |
| the namespaces (derived by the system from the distributions) | `gcloud-runtime`, `gcloud-tofu`, `gcloud-state` | `gcp-runtime`, `gcp-tofu`, `gcp-state` |
| the runtime's type word | `gcloud`; qualified `gcloud-runtime/gcloud` | `gcp`; qualified `gcp-runtime/gcp` |
| the key of an image-source block for the runtime | `gcloud:` | `gcp:` |
| the name the runtime's provider-specific image registers under | `gcloud` | `gcp` |
| the runtime package's test support, which cs-image-system's tests import | `cs_image_system.gcloud_runtime.testing` | `cs_image_system.gcp_runtime.testing` |
| the workspace root (never published) | `cs-image-system-google-cloud-workspace` | `cs-image-system-gcp-plugin-workspace` |

## The entry points

| Group | Name | Value |
| --- | --- | --- |
| `cs_image_system.plugins.runtime` | `gcp` (was `gcloud`) | `cs_image_system.gcp_runtime.main:initialize` |
| `cs_image_system.plugins.instance` | `gcp-tofu-plugin` (was `gcloud-tofu-plugin`) | `cs_image_system.gcp_tofu_plugin.main:initialize` |
| `cs_image_system.plugins.state` | `gcp_state_plugin` (was `gcloud_state_plugin`) | `cs_image_system.gcp_state_plugin.main:initialize` |
| `cs_image_system.bootstrap` | `gcp` (unchanged) | `cs_image_system.gcp_runtime.bootstrap:gcp_section` |
| `cs_image_system.modules` | `modules` (unchanged) | `cs_image_system.gcp_runtime:tfmodules` |

## What does not change

- The service words, bare, and what they emit: `gcs`, `tofu-gce`,
  `tf-gcp`, `tf-gcp-pd`, `tf-gcp-gcs`, `tf-gcp-filestore`.
- The bootstrap section's name (`gcp`) and the Terraform modules' names
  (`bootstrap_gcp`, `gce_instance`, `gcp_storage_pd`,
  `gcp_storage_filestore`, `gcp_storage_gcs`).
- `gcloud` as the name of Google's command-line tool: the executable a
  configuration declares in `cfg/executables.yml`, and every command the
  family runs or writes with it.
- Any name an operator chose (a runtime called `gcloud-east1` keeps its
  name).
- What a configuration written with the new words emits: byte for byte
  what the same configuration emitted with the former words.

## What a configuration rewrites

| In a configuration | Former | New |
| --- | --- | --- |
| a Google Cloud runtime's `type:` (`cfg/runtime-builders.yml`) | `gcloud`, or `gcloud-runtime/gcloud` | `gcp`, or `gcp-runtime/gcp` |
| a qualified instance or storage word | `gcloud-tofu/<word>` | `gcp-tofu/<word>` |
| a qualified state backend word | `gcloud-state/gcs` | `gcp-state/gcs` |
| a tree's own image-source block for the runtime (`cfg/image-sources*.yml`) | the key `gcloud:` | the key `gcp:` |

Nothing else: a bare service word, a runtime's name and the `gcloud`
executable stay as written.

## What a former word gets

Refused at load, as one configuration error; nothing is generated or
applied. The refusal is the system's own; the family registers nothing
for a former word.

| Written | The refusal names |
| --- | --- |
| `type: gcloud`, where no umbrella table of words is installed | the runtime words the installed plugins register, `gcp` among them |
| `type: gcloud`, where cs-image-system's umbrella is installed, until its own change | the `gcloud` extra. **Not to be followed**: it installs the former distributions beside the new ones. Write `gcp` |
| a word in a former namespace whose bare word is unchanged (`gcloud-tofu/tofu-gce`, `gcloud-state/gcs`, ...) | the installed qualified form (`gcp-tofu/tofu-gce`, ...) and the bare word |
| `gcloud-runtime/gcp` | `gcp-runtime/gcp` and `gcp` |
| `gcloud-runtime/gcloud` | as `type: gcloud` |

## Installing the family, until cs-image-system's extra names it

The three `gcp` distributions are installed by name beside a release of
the system installed without its `gcloud` extra. cs-image-system's
extra installs the former distributions, at 0.2.3, until that
repository's own release names the new ones. The former and the new
distributions are not installed together.
