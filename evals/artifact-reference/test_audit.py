import hashlib, tempfile, unittest
from pathlib import Path
from audit_catalog import census, load_jsonl
def row(id="a",post="p"):
    return {"id":id,"post":post,"author":{"handle":"@A"},"category":"games","shares":["code","prompt"],"earlyAccess":False,"prompt":"example"}
class TestCensus(unittest.TestCase):
    def test_good(self):
        self.assertEqual(census([row()],[{"id":"x"}])["benchmark_admitted"],0)
        self.assertEqual(census([row()],[{"id":"x"}])["any_starter"],1)
    def test_duplicate(self):
        for b in [row(),row("b","p"),row("a","q")]:
            with self.assertRaises(ValueError): census([row(), b],[])
    def test_bad_shares(self):
        for shares in [["code","code"],["unknown"],"code"]:
            r=row();r["shares"]=shares
            with self.assertRaises(ValueError):census([r],[])
    def test_duplicate_resource(self):
        with self.assertRaises(ValueError):census([row()],[{"id":"x"},{"id":"x"}])
    def test_input_digest_and_duplicate_key(self):
        with tempfile.TemporaryDirectory() as root:
            f=Path(root)/"a.jsonl";f.write_bytes(b'{"id":"a","id":"b"}\n')
            with self.assertRaises(ValueError):load_jsonl(f,hashlib.sha256(f.read_bytes()).hexdigest(),1000)
            with self.assertRaises(ValueError):load_jsonl(f,"0"*64,1000)
            with self.assertRaises(ValueError):load_jsonl(f,hashlib.sha256(f.read_bytes()).hexdigest(),1)
if __name__ == "__main__":unittest.main()
