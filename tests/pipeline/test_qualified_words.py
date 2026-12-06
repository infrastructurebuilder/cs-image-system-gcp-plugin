# SPDX-FileCopyrightText: 2026 Mykel Alvis <mykelalvis@infrastructurebuilder.org>
#
# SPDX-License-Identifier: Apache-2.0

"""A configuration names the family's words bare or qualified. The
namespaces are derived from the distributions' names: ``gcp-runtime``,
``gcp-tofu`` and ``gcp-state``. Written qualified, the words run whole and
emit exactly what the bare words do (cs-image-system-3 specifications 006 and
009, released in its 0.1.15.dev1).

The former words are refused, by the system's own rules: the family registers
nothing for them (this repository's specification 002). A word written with a
former namespace (``gcloud-tofu/``, ``gcloud-state/``, ``gcloud-runtime/``)
whose bare word is still registered is refused naming the installed qualified
form (cs-image-system-3 specification 016, released in its 0.1.17.dev1). The
runtime's former word, bare (``gcloud``) or in its former namespace
(``gcloud-runtime/gcloud``), is a word no installed plugin registers: it is
refused carrying the registered words. The tests assert what is refused and
the fields the refusal carries, never its sentence."""
from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from family import FixtureRun, copy_config

from cs_image_system.base.registry import UnknownTypeError
from cs_image_system.system import testing as kit

#: (file under cfg/, list key, builder name, its qualified type)
QUALIFIED = (
    ("runtime-builders.yml", "runtime_builders", "gcloud-east1", "gcp-runtime/gcp"),
    ("instance-builders.yml", "instance_builders", "tofu-gce", "gcp-tofu/tofu-gce"),
    ("storage-builders.yml", "storage_builders", "gcp-pd", "gcp-tofu/tf-gcp-pd"),
    ("state-backends.yml", "state_backends", "gcs-east1", "gcp-state/gcs"),
)


def _qualify(root: Path, words=QUALIFIED) -> None:
    for name, key, builder, word in words:
        path = root / "cfg" / name
        data = yaml.safe_load(path.read_text())
        entry = next(e for e in data[key] if e["name"] == builder)
        entry["type"] = word
        path.write_text(yaml.safe_dump(data, sort_keys=False))


@pytest.mark.parametrize("qualified", [False, True], ids=["bare", "qualified"])
def test_the_family_words_load_bare_and_qualified(tmp_path: Path, monkeypatch, qualified: bool):
    root = copy_config(tmp_path)
    if qualified:
        _qualify(root)
    run = FixtureRun(tmp_path, monkeypatch, config_root=root)
    try:
        ctx = run.ctx
        assert type(ctx.runtime_builders["gcloud-east1"]).__module__.startswith("cs_image_system.gcp_runtime")
        assert type(ctx.instance_builders["tofu-gce"]).__module__.startswith("cs_image_system.gcp_tofu_plugin")
        assert type(ctx.storage_builders["gcp-pd"]).__module__.startswith("cs_image_system.gcp_tofu_plugin")
        assert type(ctx.state_backends["gcs-east1"]).__module__.startswith("cs_image_system.gcp_state_plugin")
    finally:
        run.restore_cwd()


@pytest.mark.parametrize("words", [QUALIFIED[:2], QUALIFIED], ids=["runtime-and-instance", "all-four"])
def test_a_whole_run_with_qualified_words_emits_the_bare_golden(tmp_path: Path, monkeypatch, golden_dir, words):
    """cs-image-system-3 specifications 006 (the runtime word, FR-008) and 009 (every builder word): a
    whole stubbed run of the fixture with its words written qualified emits, file for file, the golden
    the bare words pin. Needs the system at 0.1.15.dev1 or later, the release that carries both fixes."""
    root = copy_config(tmp_path)
    _qualify(root, words)
    run = FixtureRun(tmp_path, monkeypatch, config_root=root)
    try:
        summary = run.run("all", apply=True)
        assert summary.ok, summary.error
        kit.assert_matches(golden_dir, kit.emitted(run.generated, run.meta_state),
                           regenerate_with="(no regeneration: the qualified words must emit the bare golden)")
    finally:
        run.restore_cwd()


#: (file under cfg/, list key, builder name, the word written with a former namespace, the installed
#: qualified form the refusal names, the bare word)
FORMER = (
    pytest.param("instance-builders.yml", "instance_builders", "tofu-gce", "gcloud-tofu/tofu-gce",
                 "gcp-tofu/tofu-gce", "tofu-gce", id="instance"),
    pytest.param("storage-builders.yml", "storage_builders", "gcp-pd", "gcloud-tofu/tf-gcp-pd",
                 "gcp-tofu/tf-gcp-pd", "tf-gcp-pd", id="storage"),
    pytest.param("state-backends.yml", "state_backends", "gcs-east1", "gcloud-state/gcs",
                 "gcp-state/gcs", "gcs", id="state"),
    pytest.param("runtime-builders.yml", "runtime_builders", "gcloud-east1", "gcloud-runtime/gcp",
                 "gcp-runtime/gcp", "gcp", id="runtime"),
)


def _refusal(error: BaseException) -> UnknownTypeError | None:
    """The unknown-type refusal in ``error``'s cause chain, if any."""
    seen: BaseException | None = error
    while seen is not None:
        if isinstance(seen, UnknownTypeError):
            return seen
        seen = seen.__cause__ or seen.__context__
    return None


@pytest.mark.parametrize("name, key, builder, written, qualified, bare", FORMER)
def test_a_former_namespace_is_refused_naming_the_installed_form(tmp_path: Path, monkeypatch, name: str, key: str,
                                                                 builder: str, written: str, qualified: str,
                                                                 bare: str):
    """This repository's specification 002 (FR-005), by cs-image-system-3 specification 016's rule: the
    Google Cloud family's former namespaces (``gcloud-tofu``, ``gcloud-state``, ``gcloud-runtime``) are
    held by no installed plugin, so a word written with one whose bare word is still registered is
    refused as one configuration error, carrying the word as written, the namespace no plugin has and
    the installed qualified form (with the bare word, one class answering to it). The rule keeps no list
    of former namespaces, so these rows prove what any other former namespace would. Needs the system at
    0.1.17.dev1 or later, the release that refuses so."""
    monkeypatch.chdir(Path.cwd())                               # the load moves the working directory; this restores it
    root = copy_config(tmp_path)
    _qualify(root, [(name, key, builder, written)])
    with pytest.raises(Exception) as caught:  # noqa: B017 - the refusal is read from the cause chain below
        FixtureRun(tmp_path, monkeypatch, config_root=root)
    refused = _refusal(caught.value)
    assert refused is not None, caught.value
    assert refused.word == written
    assert getattr(refused, "namespace", None) == written.split("/")[0]
    forms = list(getattr(refused, "forms", ()))
    assert qualified in forms and bare in forms, forms


def _files(root: Path) -> set[str]:
    """Every file under ``root``, by its path from it."""
    return {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()}


@pytest.mark.parametrize("written", ["gcloud", "gcloud-runtime/gcloud"], ids=["bare", "qualified"])
def test_the_former_runtime_word_is_refused_carrying_the_registered_words(tmp_path: Path, monkeypatch, written: str):
    """This repository's specification 002 (FR-005; User Story 2, scenario 1): the runtime's former word
    is registered by no installed plugin, bare or in its former namespace (both parts of
    ``gcloud-runtime/gcloud`` changed, so the former-namespace rule does not apply to it). A runtime
    written with it is refused as one configuration error by the unknown-word refusal itself, not its
    former-namespace kind, carrying the word as written and the words the installed plugins register,
    ``gcp`` among them; and the refused load writes nothing into the configuration."""
    monkeypatch.chdir(Path.cwd())                               # the load moves the working directory; this restores it
    root = copy_config(tmp_path)
    _qualify(root, [("runtime-builders.yml", "runtime_builders", "gcloud-east1", written)])
    before = _files(root)
    with pytest.raises(Exception) as caught:  # noqa: B017 - the refusal is read from the cause chain below
        FixtureRun(tmp_path, monkeypatch, config_root=root)
    refused = _refusal(caught.value)
    assert refused is not None, caught.value
    assert type(refused) is UnknownTypeError, type(refused)      # the former-namespace refusal is a subclass
    assert refused.word == written
    assert "gcp" in refused.registered, refused.registered
    assert _files(root) == before
    assert not (root / "generated").exists() or not _files(root / "generated")
