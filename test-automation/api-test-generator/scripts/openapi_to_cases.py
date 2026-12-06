#!/usr/bin/env python3
"""Flatten an OpenAPI/Swagger spec into a list of (path, method, params, responses) tuples.

Usage: python openapi_to_cases.py <path-to-openapi.json-or-yaml>

Stdlib-only for JSON specs. YAML specs require PyYAML (falls back to a clear error if
unavailable, rather than silently failing).
"""
import json
import sys
from pathlib import Path


def load_spec(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            import yaml
        except ImportError:
            sys.exit(
                "PyYAML is required to parse YAML specs. Install it (pip install pyyaml) "
                "or pass a JSON version of the spec instead."
            )
        return yaml.safe_load(text)
    return json.loads(text)


def flatten(spec: dict) -> list[dict]:
    cases = []
    for path, path_item in spec.get("paths", {}).items():
        for method, op in path_item.items():
            if method.lower() not in ("get", "post", "put", "patch", "delete"):
                continue
            params = op.get("parameters", [])
            required_params = [p["name"] for p in params if p.get("required")]
            responses = sorted(op.get("responses", {}).keys())
            requires_auth = bool(op.get("security") or spec.get("security"))
            cases.append(
                {
                    "path": path,
                    "method": method.upper(),
                    "operation_id": op.get("operationId"),
                    "required_params": required_params,
                    "documented_responses": responses,
                    "requires_auth": requires_auth,
                    "has_error_responses": any(r.startswith(("4", "5")) for r in responses),
                }
            )
    return cases


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    spec = load_spec(Path(sys.argv[1]))
    cases = flatten(spec)
    print(json.dumps(cases, indent=2))

    gaps = [c for c in cases if not c["has_error_responses"]]
    if gaps:
        print(f"\n# {len(gaps)} endpoint(s) with no documented error responses:", file=sys.stderr)
        for c in gaps:
            print(f"#   {c['method']} {c['path']}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
