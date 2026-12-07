# Quickstart: proving the family is named gcp

Run from this repository's root, with cs-image-system's virtual
environment off the `PATH` (`unset VIRTUAL_ENV`). Each box's last line
is its check. A box marked **the operator's** changes something only
the operator may change; nothing else here runs it. Boxes 1 to 7 are
walked on the branch before the merge; boxes 8 to 16 after it, in
order ([contracts/first-release.md](contracts/first-release.md)).

The commands that name the repository use its new address from box 8
on. The shell is zsh.

## Before the merge

### 1. The acceptance tests (SC-005)

```sh
# 1 -- box 1 of 16 -- v1 -- about 2 minutes
just test
```

Expected: passes, none skipped.

### 2. The golden did not move (FR-006)

```sh
# 2 -- box 2 of 16 -- v1
git diff --stat e42b11b -- tests/golden; git diff --quiet e42b11b -- tests/golden && echo "golden: unmoved"
```

Expected: no file listed, then `golden: unmoved`. A file listed is read
whole and explained in the tasks' records before anything else goes on.

### 3. The new words load and emit; the former are refused (SC-003)

```sh
# 3 -- box 3 of 16 -- v1
just pytest tests/pipeline/test_qualified_words.py tests/pipeline/test_golden.py -q
```

Expected: passes. The cases: the fixture, its runtime written `type:
gcp`, emits the golden with bare and with qualified words; `type:
gcloud` is refused carrying the registered words, `gcp` among them; a
word in each former namespace is refused carrying the installed form.

### 4. The former names, strictly (SC-002)

```sh
# 4 -- box 4 of 16 -- v1
git grep -l -e 'cs-image-system-google-cloud' -e 'cs-image-system-gcloud-' -e 'gcloud_runtime' -e 'gcloud_tofu_plugin' -e 'gcloud_state_plugin' -e 'gcloud-runtime' -e 'gcloud-tofu' -e 'gcloud-state' -e 'type: gcloud' -e '\[gcloud\]' -- . ':!specs/001-installable-rule' ':!specs/002-rename-repository'
```

Expected: only the files the plan allows, each for the reason beside
it:

| File | Why it still holds a former name |
| --- | --- |
| `README.md` | the install section: what cs-image-system's extra is still called, and the table of what a configuration rewrites |
| `docs/RELEASING.md` | its correction of 2026-12-04, a record of history |
| `.specify/memory/constitution.md` | the record of amendment 1.0.1 names the former title |
| `tests/pipeline/test_qualified_words.py` | the former words, written to be refused |
| `tests/pipeline/starter_support.py` | the former word the system's starter still writes, which it rewrites in its copy |

Any other file is a statement left behind.

### 5. The word `gcloud` wherever it remains (SC-002)

```sh
# 5 -- box 5 of 16 -- v1
git grep -n -w -e 'gcloud' -- . ':!specs/001-installable-rule' ':!specs/002-rename-repository' ':!uv.lock' | grep -v -e 'gcloud-east1'
```

Expected: every line is one of the kinds the specification allows:
Google's command-line tool (an executable, a command, the action that
installs it); a record of history; what cs-image-system's extra is
still called; or a former word written to be refused or rewritten
(box 4's last two rows). The tasks' records give the count of each
kind. A line of no kind is a statement left behind.

### 6. The release command takes a development version (FR-011)

```sh
# 6 -- box 6 of 16 -- v2 -- about 1 minute (it installs the lock first)
env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4.dev1 test yes; git status --short
```

Why v2: with an upload token in its environment `scripts/release`
plans, and in the real form makes, an upload of its local build before
the tag, the alternative the plan refused (D3); the operator's shell
holds `TEST_PYPI_TOKEN`, so the command is run with both names taken
out of its environment.

Expected: the plan in one line (`0.2.3 -> 0.2.4.dev1: free on both
indexes, untagged; published by the tag's push`), `dry`, and nothing
after it: the checkout is unchanged.

### 7. The full test

```sh
# 7 -- box 7 of 16 -- v2 -- about 3 minutes (156 s on 2026-12-06)
just full-test
```

Expected: `full-test: passed`.

## After the merge

### 8. The rename (SC-001) -- the operator's

```sh
# 8 -- box 8 of 16 -- v1 -- the operator's
export GH_PAGER=cat
gh repo rename cs-image-system-gcp-plugin --repo infrastructurebuilder/cs-image-system-google-cloud --yes
git remote set-url origin git@github.com:infrastructurebuilder/cs-image-system-gcp-plugin.git
gh api repos/infrastructurebuilder/cs-image-system-gcp-plugin --jq .full_name; gh api repos/infrastructurebuilder/cs-image-system-google-cloud --jq .full_name
```

Expected: `infrastructurebuilder/cs-image-system-gcp-plugin` twice, the
second through the redirect.

### 9. The federation admits the new name (FR-013) -- the operator's

Due right after box 8 and before box 10. It changes who may sign in;
it creates nothing and costs nothing.

```sh
# 9 -- box 9 of 16 -- v1 -- the operator's
P=csis-sandbox; N=$(gcloud projects describe "$P" --format='value(projectNumber)')
SA="csis-github-readonly@${P}.iam.gserviceaccount.com"
M="principalSet://iam.googleapis.com/projects/${N}/locations/global/workloadIdentityPools/github/attribute.repository/infrastructurebuilder"
gcloud iam workload-identity-pools providers update-oidc github --workload-identity-pool=github --location=global --project="$P" --attribute-condition="assertion.repository in ['infrastructurebuilder/cs-image-system-testconfig', 'infrastructurebuilder/cs-image-system-gcp-plugin']"
gcloud iam service-accounts add-iam-policy-binding "$SA" --project="$P" --role=roles/iam.workloadIdentityUser --member="${M}/cs-image-system-gcp-plugin"
gcloud iam service-accounts remove-iam-policy-binding "$SA" --project="$P" --role=roles/iam.workloadIdentityUser --member="${M}/cs-image-system-google-cloud"
gcloud iam workload-identity-pools providers describe github --workload-identity-pool=github --location=global --project="$P" --format='value(attributeCondition)'; gcloud iam service-accounts get-iam-policy "$SA" --project="$P" --format='value(bindings.members)'
```

Expected: the condition and the members name
`cs-image-system-testconfig` and `cs-image-system-gcp-plugin`, and
`cs-image-system-google-cloud` nowhere.

### 10. One dispatched `live` run (SC-006)

```sh
# 10 -- box 10 of 16 -- v1 -- the run's time is not known here
export GH_PAGER=cat; R=infrastructurebuilder/cs-image-system-gcp-plugin
gh workflow run CI --repo "$R" --ref develop -f live=true; sleep 15
id=$(gh run list --repo "$R" --workflow ci.yml --event workflow_dispatch --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch "$id" --repo "$R" --exit-status >/dev/null
gh run view "$id" --repo "$R" --json jobs --jq '.jobs[] | .name, (.steps[] | "  \(.conclusion)  \(.name)")'
```

Expected: under `live`, `success  Federated Google Cloud credentials`
and `success  Live tests`; no step `skipped`. The run reads Google
Cloud and creates nothing.

### 11. The development version, and its expected refusal (FR-011)

```sh
# 11 -- box 11 of 16 -- v2 -- as long as box 7, then the run
env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4.dev1
git push origin HEAD v0.2.4.dev1; sleep 15
export GH_PAGER=cat; R=infrastructurebuilder/cs-image-system-gcp-plugin
id=$(gh run list --repo "$R" --workflow publish.yml --limit 1 --json databaseId --jq '.[0].databaseId'); echo "$id"
gh run watch "$id" --repo "$R" >/dev/null; gh run view "$id" --repo "$R" --json jobs --jq '.jobs[] | "\(.conclusion)  \(.name)"'
```

Why v2: as box 6. With `TEST_PYPI_TOKEN` in its environment the
release would upload its local build before the tag (D3 refused it:
the workflow's build of the same version may differ, and the index
takes no second file under one name). Its plan line must say
`published by the tag's push` before anything else is read.

Expected: `success  build` and `failure  testpypi`. The failure is the
index refusing a repository no project names yet; nothing was uploaded.

### 12. The three projects are created -- the operator's, the one upload with a token

```sh
# 12 -- box 12 of 16 -- v1 -- the operator's
export GH_PAGER=cat; R=infrastructurebuilder/cs-image-system-gcp-plugin
id=$(gh run list --repo "$R" --workflow publish.yml --limit 1 --json databaseId --jq '.[0].databaseId'); D=$(mktemp -d)
gh run download "$id" --name dist --dir "$D" --repo "$R"
read -rs "UV_PUBLISH_TOKEN?TestPyPI token (not shown): "; echo
UV_PUBLISH_TOKEN="$UV_PUBLISH_TOKEN" uv publish --index testpypi "$D"/*0.2.4.dev1*; unset UV_PUBLISH_TOKEN
for n in runtime tofu state; do curl -s -o /dev/null -w "%{http_code} cs-image-system-gcp-$n-plugin\n" "https://test.pypi.org/pypi/cs-image-system-gcp-$n-plugin/json"; done
```

Expected: `200` three times. The token is typed at the prompt, is in no
file and no history, and is unset by the same line that used it.

**Then, in the browser, the operator's**: on
[test.pypi.org](https://test.pypi.org), for each of the three projects,
**Manage**, **Publishing**, **Add a new publisher**, **GitHub**:

| Field | Value |
| --- | --- |
| Owner | `infrastructurebuilder` |
| Repository name | `cs-image-system-gcp-plugin` |
| Workflow name | `publish.yml` |
| Environment name | `testpypi` |

### 13. The renamed repository may publish

```sh
# 13 -- box 13 of 16 -- v1 -- the wait is an hour at most, usually minutes
export GH_PAGER=cat; R=infrastructurebuilder/cs-image-system-gcp-plugin
id=$(gh run list --repo "$R" --workflow publish.yml --limit 1 --json databaseId --jq '.[0].databaseId')
gh run rerun "$id" --failed --repo "$R"; sleep 15; gh run watch "$id" --repo "$R" --exit-status >/dev/null
gh run view "$id" --repo "$R" --json jobs --jq '.jobs[] | "\(.conclusion)  \(.name)"'
just published 0.2.4.dev1
```

Expected: `success  testpypi`, then `published: 0.2.4.dev1 is published
and installable`. A rerun that fails with `403 ... OIDC scoped token is
not valid for project` met the index's lag after box 12: run the box
again a minute later.

### 14. The first release (SC-004)

```sh
# 14 -- box 14 of 16 -- v2 -- as long as box 7, then the run and the wait
env -u UV_PUBLISH_TOKEN -u TEST_PYPI_TOKEN just release 0.2.4
git push origin HEAD v0.2.4; sleep 15
export GH_PAGER=cat; R=infrastructurebuilder/cs-image-system-gcp-plugin
id=$(gh run list --repo "$R" --workflow publish.yml --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch "$id" --repo "$R" --exit-status >/dev/null; gh run view "$id" --repo "$R" --json jobs --jq '.jobs[] | .name, (.steps[] | "  \(.conclusion)  \(.name)")'
just published 0.2.4
```

Why v2: as box 6. The release is published by the tag's push alone,
so no upload token is in the command's environment (D3).

Expected: under `testpypi`, `success  Publish to TestPyPI`, with no
token anywhere; then `published: 0.2.4 is published and installable`.

### 15. From the index, beside the system (SC-003; User Story 1, scenario 3; User Story 2, scenario 3)

On the operator's machine, where the fixture's tools are at
`/usr/local/bin`, with a Google Cloud session (application default
credentials) that can read the fixture's project. `SYS` is the system's
newest release when the box is walked (0.1.19.dev1 from late on
2026-12-06), installed without its `gcloud` extra.

```sh
# 15 -- box 15 of 16 -- v3 -- about 1 minute
T=$(mktemp -d); SYS=0.1.19.dev1
uv venv -q --python 3.13 "$T/venv"
uv pip install -q --python "$T/venv/bin/python" --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ --index-strategy unsafe-first-match "cs-image-system==$SYS" cs-image-system-gcp-runtime-plugin==0.2.4 cs-image-system-gcp-tofu-plugin==0.2.4 cs-image-system-gcp-state-plugin==0.2.4
cp -R tests/fixture "$T/new"; cp -R tests/fixture "$T/old"; sed -i.bak 's/^  type: gcp$/  type: gcloud/' "$T/old/cfg/runtime-builders.yml"
export CSIS_CONFIG_IDENTITY="$T/new/.age-identity"
"$T/venv/bin/cs-image-system" --root-dir "$T/new" validate --online >/dev/null 2>&1; echo "new words: exit $?"
"$T/venv/bin/cs-image-system" --root-dir "$T/old" validate 2>&1 | grep -c "cs-image-system\[gcloud\]"; ls "$T/old/generated" 2>/dev/null | wc -l
```

Why v3: walked on 2026-12-06 (T049), v2 could not pass. It left the
shell's own `CSIS_CONFIG_IDENTITY` in place, which cannot open the
fixture's encrypted values, so both copies failed before any word was
read; it now uses the fixture's own identity, as the family's live test
does. And the fixture's runtime declares the network `default`, which an
offline `validate` refuses until `meta-state/runtime-facts.yaml` records
it, so the new words are validated `--online`: it reads the project's
networks, records them in the scratch copy, and creates nothing.

Expected: `new words: exit 0`; then `1` or more (the system's line for
`type: gcloud` names its `gcloud` extra, until cs-image-system's own
change), and `0` (nothing generated). The README's install section
says not to follow that line.

### 16. Both sets in one environment, observed once (research R5)

Not a requirement: an observation, recorded once so the install
document's warning is exact.

```sh
# 16 -- box 16 of 16 -- v3 -- about 1 minute
T=$(mktemp -d); SYS=0.1.19.dev1
uv venv -q --python 3.13 "$T/venv"
uv pip install -q --python "$T/venv/bin/python" --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ --index-strategy unsafe-first-match "cs-image-system[gcloud]==$SYS" cs-image-system-gcp-runtime-plugin==0.2.4 cs-image-system-gcp-tofu-plugin==0.2.4 cs-image-system-gcp-state-plugin==0.2.4
cp -R tests/fixture "$T/both"; export CSIS_CONFIG_IDENTITY="$T/both/.age-identity"
"$T/venv/bin/cs-image-system" --root-dir "$T/both" validate 2>&1 | grep -i -e "both register" -e "ambiguous" -e "two distributions" | head -5
```

Why v3: the fixture's own identity, as box 15's v3.

Expected: at least one line of the system's own saying the two sets
meet (research R5 lists the four it may be). The lines are copied into
the tasks' records.
