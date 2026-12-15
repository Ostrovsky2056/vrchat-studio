---
name: vrchat-studio
description: Plan, create, test, package, or update original VRChat digital products for a BOOTH seller. Use for outfits, hair, accessories, scenes, and source assets, from market evidence and original design to buyer-ready release. Not for personal avatar changes unrelated to a product.
---

# VRChat Studio

Start at the first unfinished requested stage. Record product type, exact supported platform and avatar/version, selling point, whether the deliverable is a source asset or Unity-ready, and the requested stop: design, prototype, test, draft, or publish. Do not restart completed stages without a reason.

For versioned work, read [Git workflow](references/git-workflow.md) before changing the project. Use `feature/vX.Y.Z` for implementation, `release/vX.Y.Z` for release validation, and tag only the accepted release. Do not overwrite the project’s existing protection rules or commit unrelated changes.

1. **Research and brief.** Read [research and design](references/research-design.md). Record actual listing evidence and distinguish price, likes, and known orders. Choose one visible design goal and one functional test that would disprove it.
2. **Build or import.** If a Unity project is involved, run scripts/doctor.py against the intended project before edits; it is read-only and does not replace an editor health check. Read [asset production](references/asset-production.md). Work in a copy and keep source files. Blender is an adapter, never a prerequisite: choose the appropriate tool or import legally usable existing assets. Inspect renders and re-imports, not just export success.
3. **Prove behavior.** Read [QA and releases](references/qa-release.md). Select the branch for outfit/hair, accessory, or world. Treat Editor, baked avatar, local client, and a remote observer as distinct evidence. Do not fake a higher tier.
4. **Package and publish.** Read [listing and updates](references/listing-updates.md). Package only items intended for buyers, with Japanese instructions by default for a Japanese listing. Record the exact ZIP hash. Run scripts/release_gate.py on the external evidence manifest. This is an evidence consistency check, not an authorization mechanism. Publish only on actual user authorization for that item and stage. Reopen the seller record and verify the public page. Keep legacy download availability unless the owner explicitly asks otherwise.

Keep the evidence manifest and license inventory outside the skill repository. Stop at the requested stage. If one gate is blocked, continue independent reversible work and report exactly what remains.

