"""Fail closed on incomplete evidence; never perform a marketplace write."""
import argparse, hashlib, json, re
from pathlib import Path

REQUIRED = ("licenses", "package_contents", "local_qa", "claimed_client_behavior")
DISCLOSURES = ("实机未验证", "実機未検証", "実機での動作は未検証", "not tested in-client")

def verify(file):
    file = Path(file).resolve()
    root = file.parent
    def inside(relative):
        if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
            return None
        p = (root / relative).resolve()
        return p if p.is_relative_to(root) and p.is_file() else None
    try:
        data = json.loads(file.read_text(encoding="utf-8-sig"))
        if data["schema_version"] != 1:
            return ["Unsupported schema_version"]
        info = data["artifact"]
        artifact = inside(info["path"])
        expected = info["sha256"]
        if not artifact or not isinstance(expected,str) or not re.fullmatch("[0-9a-f]{64}", expected):
            return ["Missing artifact or invalid SHA-256"]
        h = hashlib.sha256()
        with artifact.open("rb") as stream:
            for chunk in iter(lambda:stream.read(65536), b""):
                h.update(chunk)
        if h.hexdigest() != expected:
            return ["Artifact digest mismatch"]
        result = []
        for key in REQUIRED:
            c = data["checks"].get(key, {})
            st = c.get("status")
            if st == "waived":
                notes = data.get("public_notes", "").lower()
                if key != "claimed_client_behavior" or not any(x in notes for x in DISCLOSURES):
                    result.append(f"{key}: invalid waiver or missing public disclosure")
            elif st != "pass":
                result.append(f"{key}: not passed")
            if c.get("artifact_sha256") != expected:
                result.append(f"{key}: evidence bound to different artifact")
            ev = inside(c.get("evidence"))
            if not ev or ev.stat().st_size == 0 or ev == artifact or ev == file:
                result.append(f"{key}: evidence missing, empty, or refers to the artifact/manifest")
        return result
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        return [f"Invalid manifest: {exc}"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest")
    errors = verify(p.parse_args().manifest)
    print(json.dumps({"evidence_consistent": not errors,"errors":errors},ensure_ascii=True))
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
