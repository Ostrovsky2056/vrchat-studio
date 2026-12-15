# QA and release evidence

Use the exact artifact and version advertised. Save reimport logs, shots and test results. Mark a test pass only when what it claims was directly observed. Check common poses at consistent cameras and light, and report where the intersections are instead of a single aesthetic score.

| Type | Minimum useful checks |
| --- | --- |
| Clothing or hair | Right avatar/version and bone mapping; front/side/back; arms down/up, sit and head pitch; combined hair/collar; relevant shape keys and hidden parts; clean import. |
| Accessory | Mount and position, show/hide, stop/restart, animation conditions, visibility in bright and dark scenarios. When claiming sync, require actor plus a distinct observer in a real session; log order, separation or reset, platform and build. |
| Scene | Reopen in clean project, spawn paths, collision and sightlines; then local client; online observers for networked interactions. |
| Source only | Reimport, dimensions and paths; never infer client support from FBX validity. |

Keep local, actual client and multiplayer evidence separate. A user can explicitly waive the real-client gate for a particular release; only a new release with a clear public disclosure and an approval record can pass this exception. A waiver never changes the check's result from unverified to passed.

Evidence manifest: see [manifest schema](manifest.md). It lives next to the evidence folder and release asset; paths are relative to it. Re-run the local gate on the final ZIP after any packaging change, and separately inspect the actual ZIP inventory.
