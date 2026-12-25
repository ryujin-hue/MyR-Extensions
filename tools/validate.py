#!/usr/bin/env python3
"""Dependency-free structural validator for MyR extension fixtures."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CAPABILITIES = {"search", "details", "chapters", "pages", "latest"}

def load(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)

def main():
    manifests = sorted((ROOT / "extensions").glob("*/manifest.json"))
    if not manifests:
        raise ValueError("No extension fixtures found")
    for path in manifests:
        manifest = load(path)
        required = {"schemaVersion", "id", "name", "version", "apiVersion", "language",
                    "description", "baseUrl", "capabilities", "permissions", "entry"}
        assert set(manifest) == required
        assert manifest["schemaVersion"] == manifest["apiVersion"] == 1
        assert re.fullmatch(r"[a-z0-9][a-z0-9._-]{2,63}", manifest["id"])
        assert manifest["baseUrl"].startswith("https://")
        assert manifest["entry"] == "source.json"
        assert set(manifest["capabilities"]) <= CAPABILITIES and manifest["capabilities"]
        assert set(manifest["permissions"]) == {"network"}
        source = load(path.parent / manifest["entry"])
        assert set(source) == {"id", "baseUrl", "requests"}
        assert source["id"] == manifest["id"]
        assert source["baseUrl"].startswith("https://")
        assert set(source["requests"]) <= CAPABILITIES
        for request in source["requests"].values():
            assert request["method"] == "GET"
            endpoint = request["path"]
            assert endpoint and not endpoint.startswith("/") and "://" not in endpoint
            assert ".." not in pathlib.PurePosixPath(endpoint).parts
        print(f"OK: {path.parent.name}")
    print(f"Validated {len(manifests)} fixture(s).")

if __name__ == "__main__":
    try:
        main()
    except (AssertionError, KeyError, ValueError, json.JSONDecodeError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
