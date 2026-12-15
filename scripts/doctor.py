"""Report prerequisites without modifying a Unity project or installing software."""
import argparse, json, re, shutil
from pathlib import Path

def scan(project, model_tool=None):
    root = Path(project).resolve()
    dirs = {k: (root/k).is_dir() for k in ("Assets", "Packages", "ProjectSettings")}
    result = {"unity_project": all(dirs.values()), "directories": dirs,
              "editor_version": None, "declared_packages": {}, "modelling_tool": model_tool,
              "model_tool_on_path": bool(shutil.which(model_tool)) if model_tool else None,
              "read_errors": []}
    if not result["unity_project"]:
        return result
    version = root/"ProjectSettings"/"ProjectVersion.txt"
    try:
        line = re.search(r"^m_EditorVersion:\s*(\S+)", version.read_text(encoding="utf-8-sig"), re.M)
        if line:
            result["editor_version"] = line[1]
    except (OSError, UnicodeError) as e:
        result["read_errors"].append(str(e))
    for file in ("manifest.json","vpm-manifest.json","packages-lock.json"):
        path = root/"Packages"/file
        if not path.is_file():
            continue
        try:
            js = json.loads(path.read_text(encoding="utf-8-sig"))
            result["declared_packages"][file] = {
                name: row.get("version") if isinstance(row, dict) else row
                for name, row in js.get("dependencies", {}).items()
                if name.startswith(("com.vrchat.", "nadena.dev.", "jp.lilxyzw."))
            }
        except (OSError, UnicodeError, ValueError, TypeError, AttributeError) as e:
            result["read_errors"].append(f"{file}: {e}")
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project")
    p.add_argument("--model-tool", help="Optional executable name. Omit if importing existing assets.")
    args=p.parse_args()
    r=scan(args.project,args.model_tool)
    print(json.dumps(r,indent=2,ensure_ascii=True))
    return 0 if r["unity_project"] and r["editor_version"] and not r["read_errors"] else 1

if __name__=="__main__":
    raise SystemExit(main())

