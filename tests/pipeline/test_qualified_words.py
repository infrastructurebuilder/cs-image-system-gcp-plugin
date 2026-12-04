# SPDX-FileCopyrightText: 2026 Mykel Alvis <mykelalvis@infrastructurebuilder.org>
#
# SPDX-License-Identifier: Apache-2.0

"""A configuration names the family's words bare or qualified. The
namespaces are derived from the distributions' names: ``gcloud-runtime``,
``gcloud-tofu`` and ``gcloud-state`` (cs-image-system-3 specification 016
renamed the last two); the bare words are unchanged, so a tree written with
them loads as before. Written qualified, the words also run whole and emit
exactly what the bare words do (cs-image-system-3 specifications 006 and 009,
released in its 0.1.15.dev1). A word written with a former namespace
(``tf-gcp/``, ``gcs-state/``) is refused, naming the installed qualified form
(cs-image-system-3 specification 016, released in its 0.1.17.dev1); the tests
assert what is refused and the names the refusal carries, never its sentence."""
from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from family import FixtureRun, copy_config

from cs_image_system.base.registry import UnknownTypeError
from cs_image_system.system import testing as kit

#: (file under cfg/, list key, builder name, its qualified type)
QUALIFIED = (
    ("runtime-builders.yml", "runtime_builders", "gcloud-east1", "gcloud-runtime/gcloud"),
    ("instance-builders.yml", "instance_builders", "tofu-gce", "gcloud-tofu/tofu-gce"),
    ("storage-builders.yml", "storage_builders", "gcp-pd", "gcloud-tofu/tf-gcp-pd"),
    ("state-backends.yml", "state_backends", "gcs-east1", "gcloud-state/gcs"),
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
        assert type(ctx.runtime_builders["gcloud-east1"]).__module__.startswith("cs_image_system.gcloud_runtime")
        assert type(ctx.instance_builders["tofu-gce"]).__module__.startswith("cs_image_system.gcloud_tofu_plugin")
        assert type(ctx.storage_builders["gcp-pd"]).__module__.startswith("cs_image_system.gcloud_tofu_plugin")
        assert type(ctx.state_backends["gcs-east1"]).__module__.startswith("cs_image_system.gcloud_state_plugin")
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
    pytest.param("instance-builders.yml", "instance_builders", "tofu-gce", "tf-gcp/tofu-gce",
                 "gcloud-tofu/tofu-gce", "tofu-gce", id="tf-gcp"),
    pytest.param("state-backends.yml", "state_backends", "gcs-east1", "gcs-state/gcs",
                 "gcloud-state/gcs", "gcs", id="gcs-state"),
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
    """cs-image-system-3 specification 016 (FR-005, SC-003): the Google Cloud family's former namespaces
    are held by no installed plugin, so a word written with one is refused as one configuration error,
    carrying the word as written, the namespace no plugin has and the installed qualified form (with the
    bare word, one class answering to it). Needs the system at 0.1.17.dev1 or later, the release that
    refuses so."""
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
