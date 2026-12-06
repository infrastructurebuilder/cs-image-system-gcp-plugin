# Data model: the Google Cloud family is named gcp

Nothing here is stored by the family. The entities are names, the
places they are written, and two records kept outside the repository.

## The family's names

One row per name; [contracts/names.md](contracts/names.md) is the full
table.

| Field | Former | New | Derived from |
| --- | --- | --- | --- |
| repository | `infrastructurebuilder/cs-image-system-google-cloud` | `infrastructurebuilder/cs-image-system-gcp-plugin` | the operator's rename on GitHub |
| distribution (three) | `cs-image-system-gcloud-{runtime,tofu,state}-plugin` | `cs-image-system-gcp-{runtime,tofu,state}-plugin` | each `packages/*/pyproject.toml` |
| import package (three) | `cs_image_system.gcloud_runtime`, `.gcloud_tofu_plugin`, `.gcloud_state_plugin` | `cs_image_system.gcp_runtime`, `.gcp_tofu_plugin`, `.gcp_state_plugin` | the source directories |
| namespace (three) | `gcloud-runtime`, `gcloud-tofu`, `gcloud-state` | `gcp-runtime`, `gcp-tofu`, `gcp-state` | the distribution's name, by the system (research R3) |
| runtime type word | `gcloud` | `gcp` | the runtime's registration |
| image-source key | `gcloud:` | `gcp:` | the runtime type word |

Rules:

- A name has one form at a time: nothing registers, ships or documents
  a former form as an alias (FR-005).
- The namespaces are never written in the sources; they follow the
  distributions.
- The three distributions carry one version, and the OpenTofu plugin
  pins the runtime plugin at exactly it.

## The words that stay

`gcs`, `tofu-gce`, `tf-gcp`, `tf-gcp-pd`, `tf-gcp-gcs`,
`tf-gcp-filestore` (service words); `gcp` (the bootstrap section);
`gcloud` where it names Google's command-line tool; `gcloud-east1` (the
fixture runtime's name, a label). Rule: none of them changes, in the
sources, the fixture or the golden (FR-004, FR-006).

## A statement naming the family

A place a name is written: a manifest's name, URL, dependency or entry
point; an import; a `type:` in the fixture; a test's expectation; a
workflow's condition or path; a document's prose or link.

| Kind | Rule |
| --- | --- |
| names the family, its packages or its runtime word | takes the new form |
| records history (a completed specification's files, the release document's correction of 2026-12-04, the constitution's record of its amendments) | keeps its words; only a link that would break is repointed |
| names Google's command-line tool | stays |
| says what cs-image-system's extra is still called | says `gcloud`, and that it is the former name (the install document alone) |
| writes a former word in order to show it refused (the refusal's tests, the install document's table of what to rewrite) | keeps the former word, as former |

## The publishing record

Per distribution, on TestPyPI. Its states, in order:

| State | Reached by | Then |
| --- | --- | --- |
| absent | (2026-12-06: all three) | nothing can publish it |
| exists, no publisher | the operator's upload of the development version's files, with a token | a workflow run is still refused |
| names its trusted publisher | the operator: owner `infrastructurebuilder`, repository `cs-image-system-gcp-plugin`, workflow `publish.yml`, environment `testpypi` | the workflow publishes by its tag's push, no token |

Rule: the first release is not tagged until all three are in the last
state (FR-011).

The former projects keep their releases; their last is 0.2.3 and none
follows (FR-012).

## The family's version line

`0.2.3` (the former names' last) → `0.2.4.dev1` (the `gcp` names; it
creates the projects) → `0.2.4` (the first `gcp` release; it carries
the link corrections of cs-image-system's specification 007, T085).
Rule: only the third number moves; a version an index has held is
never cut again.

## The live check's access

Two records in Google Cloud IAM, the operator's to change (research
R10).

| Record | Admits today | Must admit |
| --- | --- | --- |
| the provider's condition | the reference and `infrastructurebuilder/cs-image-system-google-cloud` | the reference and `infrastructurebuilder/cs-image-system-gcp-plugin` |
| the read-only service account's workload-identity members | the same two | the same two, renamed |

Rule: after the change neither names the former address (SC-006), and
the reference's entry is as it was.
