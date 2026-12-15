import hashlib, json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from release_gate import verify, REQUIRED

class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.art = self.root/"candidate.zip"
        self.art.write_bytes(b"fixture payload")
        h = hashlib.sha256(self.art.read_bytes()).hexdigest()
        checks = {}
        for key in REQUIRED:
            f = self.root/f"{key}.txt"
            f.write_text("Synthetic test observation")
            checks[key]={"status":"pass","evidence":f.name,"artifact_sha256":h}
        self.man=self.root/"release.json"
        self.d={"schema_version":1,"artifact":{"path":self.art.name,"sha256":h},"checks":checks}
    def tearDown(self):
        self.tmp.cleanup()
    def run_gate(self):
        self.man.write_text(json.dumps(self.d))
        return verify(self.man)
    def test_release_evidence(self):
        self.assertEqual(self.run_gate(), [])
    def test_unverified_client_blocks(self):
        self.d["checks"]["claimed_client_behavior"]["status"]="pending"
        self.assertTrue(self.run_gate())
    def test_disclosed_client_waiver(self):
        self.d["checks"]["claimed_client_behavior"]["status"]="waived"
        self.assertTrue(self.run_gate())
        self.d["public_notes"]="VRChat \u5b9f\u6a5f\u672a\u691c\u8a3c"
        self.assertEqual(self.run_gate(),[])
    def test_cannot_waive_license(self):
        self.d["checks"]["licenses"]["status"]="waived"
        self.d["public_notes"]="Not tested in-client"
        self.assertTrue(self.run_gate())
    def test_changed_package_blocks(self):
        self.art.write_bytes(b"edited after QA")
        self.assertTrue(self.run_gate())
    def test_missing_evidence_blocks(self):
        self.d["checks"]["local_qa"]["evidence"]="../unreadable.file"
        self.assertTrue(self.run_gate())
    def test_wrong_evidence_digest_blocks(self):
        self.d["checks"]["package_contents"]["artifact_sha256"]="0"*64
        self.assertTrue(self.run_gate())

if __name__=="__main__":
    unittest.main()
