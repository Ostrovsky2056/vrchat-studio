# VRChat Studio

**An Agent Skill for creating, testing, packaging, and maintaining VRChat products for BOOTH.**

[完整中文教程](README.md) · [Skill entry point](SKILL.md) · [License](LICENSE)

Start from an idea or bring a model you have the rights to use. The workflow covers a product brief, source assets, Unity and client checks, a buyer-ready ZIP, Japanese listing copy, and versioned updates. Blender is optional; BOOTH is the only supported marketplace in v0.1.3.

## First run

Install the skill separately from your product repository:

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Ostrovsky2056/vrchat-studio.git "$HOME/.agents/skills/vrchat-studio"
```

Open Codex in your product project and invoke `$vrchat-studio`. Try: “Build a PC VRChat photo countdown prop. I already have a licensed test avatar and FBX. Stop at a Unity test package and a BOOTH listing draft; do not publish.”

| Stage | Deliverable |
| --- | --- |
| Design | Audience, original design, allowed inputs, and testable acceptance criteria |
| Build | Editable source or a verified import, plus configured assets |
| Test | Separate records for Unity, local client, and multiplayer observation |
| Release | Clean ZIP, buyer instructions, upgrade notes, and a verified listing |

To inspect a Unity project or check a release record (Python 3.9+, standard library only):

```bash
python3 "$HOME/.agents/skills/vrchat-studio/scripts/doctor.py" "/path/to/UnityProject"
python3 "$HOME/.agents/skills/vrchat-studio/scripts/release_gate.py" "/path/to/release.json"
```

A green release check means the evidence matches the artifact, not that a player tested it or a seller approved publication. Use `feature/vX.Y.Z` → `release/vX.Y.Z` → `main` → tag. See [Git workflow](references/git-workflow.md), [QA](references/qa-release.md), and [BOOTH updates](references/listing-updates.md).

The preflight has been used on a Windows Unity project and the release gate has seven automated tests. A fresh product has not yet been taken through live multiplayer and BOOTH publication using this Skill end to end. This repository does not include avatars, VRChat SDKs, or paid assets. Not affiliated with VRChat or BOOTH.

