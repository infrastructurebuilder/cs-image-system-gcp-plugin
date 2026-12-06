# Contract: the first release under names new to the index

The order FR-011 fixes, and what each command does in it. The family's
release document (`docs/RELEASING.md`, "A project new to the index")
says the same for any later name.

## What `just release` accepts

| Argument | Result |
| --- | --- |
| `major`, `minor`, `patch` | the next final version (`0.2.4` to `0.2.5`), as today |
| a version written out, `X.Y.Z` | that version, as today |
| a development version written out, `X.Y.Z.devN` | that version (new) |
| anything else | refused, nothing changed, as today |

Every other rule is unchanged: a clean checkout; a version no index
ever held for any of the three; TestPyPI alone until 1.0; `full-test`
before the build; a commit and the tag `v<version>`; nothing pushed.

## The order

| # | Step | Who | After it |
| ---: | --- | --- | --- |
| 1 | The rename's branch is squash-merged into `develop` and pushed | on the operator's word | `develop` names the new repository everywhere; `Publish` would run only in a repository of the new name |
| 2 | The repository is renamed on GitHub | the operator | the new address answers and the former redirects (SC-001) |
| 3 | The federation's two access changes | the operator | the `live` job can sign in again |
| 4 | One dispatched `live` run | the operator dispatches; the run reads Google Cloud | SC-006 |
| 5 | `just release 0.2.4.dev1`, then the push of the commit and the tag | the operator's machine | the `Publish` run builds the three, and its `testpypi` job **fails as expected**: no project names a publisher yet |
| 6 | The run's own build is uploaded with a token typed for that upload and stored nowhere | the operator | the three projects exist |
| 7 | Each project is given its trusted publisher: owner `infrastructurebuilder`, repository `cs-image-system-gcp-plugin`, workflow `publish.yml`, environment `testpypi` | the operator | the workflow may publish each |
| 8 | The run's failed job is rerun | the operator | it passes, finding all files already there: the renamed repository's right to publish is proven |
| 9 | `just published 0.2.4.dev1` | the operator's machine | the three install at the development version |
| 10 | `just release 0.2.4`, the push, `just published 0.2.4` | the operator's machine | the workflow uploads the three with no token; they install (SC-004) |

Rules:

- Step 10 does not start until step 8's run is green for all three
  projects.
- The token of step 6 is the only one this specification uses. It is
  typed at a prompt that does not echo, kept in no file, no shell
  history and no secret, and unset when the upload returns.
- If the index refuses to create one of the three in step 6 (its daily
  limit on new projects), the others stay, and the step is finished on
  a later day before step 7 for that project.
- A rerun that fails with `403 ... OIDC scoped token is not valid for
  project` met the index's own lag after step 6: it is rerun a minute
  later.
- Nothing is published under the former names at any step; their last
  release stays 0.2.3.
