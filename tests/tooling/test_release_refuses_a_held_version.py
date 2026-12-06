# SPDX-FileCopyrightText: 2026 Mykel Alvis <mykelalvis@infrastructurebuilder.org>
#
# SPDX-License-Identifier: Apache-2.0

"""A release of the family never reuses a version an index has listed for
any of its three names, and never guesses when the index cannot be asked.
The index is answered by a stand-in; nothing reaches the network.

The version it cuts is a part's next final, a final written out, or a
development version written out (``X.Y.Z.devN``), and nothing else: the
last cases hold the command to those forms, and the bump configuration,
run for real on a scratch copy of the four manifests, to writing them."""
from __future__ import annotations

import importlib.machinery
import importlib.util
import json
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "release"


def _release():
    loader = importlib.machinery.SourceFileLoader("family_release", str(SCRIPT))
    spec = importlib.util.spec_from_loader("family_release", loader)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def _index(listed: dict[str, list[str]]):
    def fetch(url: str) -> bytes | None:
        name = url.split("/pypi/")[1].split("/")[0]
        if name not in listed:
            return None                                   # a name the index does not know
        return json.dumps({"releases": {v: [] for v in listed[name]}}).encode()
    return fetch


def test_a_version_any_of_the_three_names_holds_is_named():
    release = _release()
    fetch = _index({"cs-image-system-gcp-runtime-plugin": ["0.1.10", "0.2.0"],
                    "cs-image-system-gcp-tofu-plugin": ["0.1.10"]})
    assert release.held("0.2.0", "pypi", fetch) == ["cs-image-system-gcp-runtime-plugin"]
    assert release.held("0.1.10", "pypi", fetch) == ["cs-image-system-gcp-runtime-plugin",
                                                     "cs-image-system-gcp-tofu-plugin"]


def test_a_version_none_holds_is_free():
    release = _release()
    assert release.held("0.2.1", "test", _index({"cs-image-system-gcp-state-plugin": ["0.2.0"]})) == []
    assert release.held("0.2.1", "pypi", _index({})) == []          # a name the index does not know


def test_an_index_that_cannot_be_asked_refuses_rather_than_guess():
    release = _release()

    def down(url: str) -> bytes | None:
        raise release.Refused("the index could not be asked")
    with pytest.raises(release.Refused):
        release.held("0.2.1", "pypi", down)


def test_a_version_either_index_ever_held_refuses_the_release(monkeypatch):
    """A version either index ever listed is refused before anything changes
    (PyPI's from before 1.0's decision among them)."""
    release = _release()
    listed = {"pypi": {"cs-image-system-gcp-state-plugin": ["0.2.0"]},
              "test": {"cs-image-system-gcp-state-plugin": ["0.2.0", "0.2.1"]}}
    monkeypatch.setattr(release, "held", lambda version, index, fetch=None: [
        n for n, vs in listed[index].items() if version in vs])
    monkeypatch.setattr(release, "sh", lambda *cmd, **kw: type("Done", (), {"stdout": "0.2.1\n" if "show" in cmd
                                                                            else "", "returncode": 0})())
    monkeypatch.delenv("UV_PUBLISH_TOKEN", raising=False)
    monkeypatch.delenv("PYPI_TOKEN", raising=False)
    with pytest.raises(release.Refused, match="test already lists 0.2.1"):
        release.release("0.2.1", "test", dry=True)


def test_without_a_token_the_dry_form_plans_the_tag_and_no_upload(monkeypatch, capsys):
    release = _release()
    monkeypatch.setattr(release, "held", lambda version, index, fetch=None: [])
    monkeypatch.setattr(release, "sh", lambda *cmd, **kw: type("Done", (), {"stdout": "0.2.0\n" if "show" in cmd
                                                                            else "", "returncode": 0})())
    for name in ("UV_PUBLISH_TOKEN", "PYPI_TOKEN", "TEST_PYPI_TOKEN"):
        monkeypatch.delenv(name, raising=False)
    assert release.release("0.2.0", "test", dry=True) == 0
    said = capsys.readouterr().out
    assert "published by the tag's push" in said and "uv publish" not in said and "tag v0.2.0" in said


def test_pypi_is_refused_naming_the_decision_before_anything_is_asked(monkeypatch, capsys):
    """Until 1.0 a release goes to TestPyPI alone (cs-image-system-3 specification 013)."""
    release = _release()

    def nothing(*a, **kw):
        raise AssertionError("asked or changed something")
    monkeypatch.setattr(release, "held", nothing)
    monkeypatch.setattr(release, "sh", nothing)
    for dry in ("yes", "no"):
        assert release.main(["patch", "pypi", dry]) == 2
        said = capsys.readouterr().out
        assert "PyPI is refused by the standing decision, TestPyPI until 1.0" in said and "nothing was changed" in said


def test_a_development_version_written_out_is_taken(monkeypatch, capsys):
    """The one development version a name new to the index needs (specification 002, plan D4)."""
    release = _release()
    assert release.new_version("0.2.4.dev1") == "0.2.4.dev1"
    monkeypatch.setattr(release, "held", lambda version, index, fetch=None: [])
    monkeypatch.setattr(release, "sh", lambda *cmd, **kw: type("Done", (), {"stdout": "0.2.3\n" if "show" in cmd
                                                                            else "", "returncode": 0})())
    for name in ("UV_PUBLISH_TOKEN", "PYPI_TOKEN", "TEST_PYPI_TOKEN"):
        monkeypatch.delenv(name, raising=False)
    assert release.release("0.2.4.dev1", "test", dry=True) == 0
    said = capsys.readouterr().out
    assert "-> 0.2.4.dev1" in said and "v0.2.4.dev1" in said, said


@pytest.mark.parametrize("word", ["0.2.4.dev", "0.2.4dev1", "0.2.4.rc1", "0.2.4.dev0"])
def test_a_word_of_neither_form_is_refused_with_nothing_changed(monkeypatch, capsys, word):
    release = _release()
    ran: list[tuple[str, ...]] = []

    def reads_only(*cmd, **kw):
        ran.append(cmd)
        return type("Done", (), {"stdout": "0.2.3\n" if "show" in cmd else "", "returncode": 0})()

    def asked(*a, **kw):
        raise AssertionError("an index was asked for a word that is no version")
    monkeypatch.setattr(release, "sh", reads_only)
    monkeypatch.setattr(release, "held", asked)
    with pytest.raises(release.Refused):
        release.new_version(word)
    assert release.main([word, "test", "no"]) == 1
    capsys.readouterr()
    # what ran read the checkout and the current version; nothing bumped, locked, built, committed or tagged
    assert all(cmd[:2] == ("git", "status") or "show" in cmd for cmd in ran), ran


def _bump(root: Path, *args: str) -> str:
    done = subprocess.run([sys.executable, "-m", "bumpversion", *args], cwd=root, text=True, capture_output=True)
    assert done.returncode == 0, done.stderr or done.stdout
    return done.stdout.strip()


def _written(root: Path) -> set[str]:
    """Every version the scratch copy's manifests carry: each package's and the root's own, the bump
    configuration's current one, and the OpenTofu plugin's exact pin on the runtime."""
    manifests = [root / "pyproject.toml", *sorted((root / "packages").glob("*/pyproject.toml"))]
    assert len(manifests) == 4, manifests
    loaded = [tomllib.loads(m.read_text()) for m in manifests]
    versions = {m["project"]["version"] for m in loaded}
    versions.add(loaded[0]["tool"]["bumpversion"]["current_version"])
    pins = [d.split("==")[1] for m in loaded for d in m["project"].get("dependencies", [])
            if d.startswith("cs-image-system-gcp-runtime-plugin==")]
    assert len(pins) == 1, pins                                  # the OpenTofu plugin's, and no other
    return versions | set(pins)


def test_the_bump_writes_a_development_version_then_its_final_and_a_part_gives_a_final(tmp_path):
    """Run for real on a copy: from the manifests' own version (0.2.3 when this was written) the
    development version of the next patch, then that patch's final, then `patch` from it."""
    shutil.copy(ROOT / "pyproject.toml", tmp_path / "pyproject.toml")
    for manifest in sorted((ROOT / "packages").glob("*/pyproject.toml")):
        target = tmp_path / manifest.relative_to(ROOT)
        target.parent.mkdir(parents=True)
        shutil.copy(manifest, target)
    major, minor, patch = (int(n) for n in _bump(tmp_path, "show", "current_version").split(".")[:3])
    final, after = f"{major}.{minor}.{patch + 1}", f"{major}.{minor}.{patch + 2}"
    development = f"{final}.dev1"
    _bump(tmp_path, "bump", "--new-version", development)
    assert _written(tmp_path) == {development}
    _bump(tmp_path, "bump", "--new-version", final)
    assert _written(tmp_path) == {final}
    assert _bump(tmp_path, "show", "--increment", "patch", "new_version") == after     # a part gives a final
    _bump(tmp_path, "bump", "patch")
    assert _written(tmp_path) == {after}
