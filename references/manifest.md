# Gate manifest format

Required: schema_version = 1; artifact = {"path":"relative.zip","sha256":"64 lowercase hex"}; checks = object; public_notes = string.
Each check has {"status":"pass|fail|pending|waived","evidence":"relative file","artifact_sha256":"same digest"}.
Required gates: licenses, package_contents, local_qa, claimed_client_behavior.
Only claimed_client_behavior may be waived, with an evidence reference to the user's release-specific waiver and public_notes explicitly saying 实机未验证, 実機未検証, 実機での動作は未検証, or not tested in-client. Record separately whether multiuser synchronization was verified. Passing licenses, package_contents or local_qa needs nonempty evidence. Passing the client gate means all advertised client behavior (including multiplayer if claimed) was tested; if the artifact is source-only, record the declared delivery target and label the check as satisfied by no client claim in the evidence.
A checksum and an evidence file are consistency checks only, not proof that the evidence is correct or that publication is authorized.
