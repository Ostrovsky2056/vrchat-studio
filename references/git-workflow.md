# Git versioning for product projects

Keep the product repository separate from the VRChat Studio repository. Keep product source local or private by default; public Skills must not carry customer assets or the seller's working files.

## Branches and the version they represent

| Ref | Purpose |
| --- | --- |
| `main` | Latest accepted release. Do not do routine development here. |
| `feature/v0.1.0` | All planned implementation for the next version. Start from the current accepted main. Use scoped commits for design, model, Unity setup, tests, and docs. |
| `release/v0.1.0` | Release candidate cut from the corresponding feature branch. Freeze new features. Only fix release blockers, adjust documentation, verify or package here. |
| `v0.1.0` | Annotated tag for the immutable released source. The accepted main commit and tested release candidate must have identical tracked content when tagged. |

Use semantic version numbers and choose the intended version before branching; do not reuse a published tag. Use `hotfix/vX.Y.Z` for urgent fixes cut from the supported release, then take the fix through `release/vX.Y.Z`. Bring release fixes back into any active development that needs them.

## Work loop

1. Confirm repository, remote, current branch and worktree state. If the repository already has applicable protected-branch or PR rules, use those rather than bypassing them. Stop before switching branches if the user's uncommitted changes would be affected. Never commit their unrelated changes.
2. Develop and commit reviewed files on `feature/vX.Y.Z`. Keep Unity `.meta` files with their assets and track relevant `Packages/` manifests and `ProjectSettings/`. Exclude `Library/`, `Temp/`, local logs, credentials and private evidence; keep bought assets out of published repositories unless redistribution is allowed. Use Git LFS when suitable for large, authorized binaries.
3. Cut `release/vX.Y.Z`. Freeze the scope, run the release checks against this branch, and build the package from the identified candidate commit. Record the product candidate commit (`product_commit`), the version of the Skill used (`skill_commit` if known), target environment, results, and ZIP SHA-256. This record supplements the read-only gate; it does not grant approval. Any shipped source or package change invalidates affected evidence; re-run before publishing.
4. After review and authorization, merge the verified release branch into `main` using the repository's policy. Ensure the merged tree matches the tested candidate (if it differs, re-test it). Tag `vX.Y.Z`; verify that the remote tag and accepted commit match. Do not assume Git publication authorizes a BOOTH update or a VRChat upload.
5. Keep the tag, corresponding published download, and release note. To roll back or patch, recover source from a known tag and make a new commit/version; do not reset published `main` or move tags. Never force-push as part of this workflow.

See [Git branches](https://git-scm.com/docs/git-branch) and [annotated tags](https://git-scm.com/book/en/v2/Git-Basics-Tagging).

