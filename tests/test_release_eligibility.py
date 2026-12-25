from pathlib import Path
import copy
import runpy
import subprocess
import tempfile
import unittest

mod=runpy.run_path(str(Path(__file__).resolve().parents[1]/"scripts/release-eligibility.py"))
initial,check,Invalid=mod["initial"],mod["check"],mod["Invalid"]
tree_sha,index=mod["tree_sha"],mod["index"]
def with_tree(t):
    return {**t,"tree":tree_sha(index(t["files"]))}

def item(name,byte="1",mode="100644"):
    return {"path":name,"sha":byte*40,"size":10,"mode":mode}

class Controls(unittest.TestCase):
    def setUp(self):
        self.tree=with_tree({"commit":"a"*40,"truncated":False,"files":[item("README.md"),item("skills.zip","2")]})
        self.m=initial(self.tree)
    def test_exact_unknown_holds(self):
        r=check(self.tree,self.m)
        self.assertEqual((r["coverage"],r["unknownRights"],r["unknownZipContents"],r["status"]),("exact",2,1,"HOLD"))
        self.assertFalse(r["releaseApproved"])
    def test_unlisted_and_missing(self):
        for rows in (self.m["files"]+[dict(item("new.md"),group="remaining-source-unreviewed",rights="unknown",evidence=None,nestedArchive="not-assessed-nonzip")],self.m["files"][:1]):
            with self.subTest(rows=rows),self.assertRaisesRegex(Invalid,"unlisted or missing"):
                check(self.tree,{**self.m,"files":rows})
    def test_changed_hash_size_mode(self):
        for k,v in (("sha","3"*40),("size",11),("mode","100755")):
            m=copy.deepcopy(self.m);m["files"][0][k]=v
            with self.subTest(k=k),self.assertRaisesRegex(Invalid,"object changed"):
                check(self.tree,m)
    def test_snapshot_identity_drift(self):
        for k in ("commit","tree"):
            with self.subTest(k=k),self.assertRaisesRegex(Invalid,"identity drift"):
                check(self.tree,{**self.m,"snapshot"+k.capitalize():"c"*40})
    def test_truncation_refused(self):
        with self.assertRaisesRegex(Invalid,"incomplete"):
            check({**self.tree,"truncated":True},self.m)
    def test_duplicate_path_refused(self):
        m=copy.deepcopy(self.m);m["files"].append(m["files"][0])
        with self.assertRaisesRegex(Invalid,"duplicate"):
            check(self.tree,m)
    def test_nested_unknown_cannot_be_relabelled(self):
        m=copy.deepcopy(self.m)
        for row in m["files"]:row.update(rights="reviewed-authorized",evidence="synthetic human evidence")
        self.assertEqual(check(self.tree,m)["status"],"HOLD")
        m["files"][1]["nestedArchive"]="reviewed-by-human"
        with self.assertRaisesRegex(Invalid,"cannot certify nested"):
            check(self.tree,m)
    def test_reviewed_no_evidence_refused(self):
        self.m["files"][0]["rights"]="reviewed-authorized"
        with self.assertRaisesRegex(Invalid,"requires evidence"):
            check(self.tree,self.m)
    def test_group_mismatch_refused(self):
        self.m["files"][0]["group"]="invented"
        with self.assertRaisesRegex(Invalid,"group mismatch"):
            check(self.tree,self.m)
    def test_positive_coverage_not_legal_permission(self):
        t=with_tree({**self.tree,"files":[item("README.md")]})
        m=initial(t);m["files"][0].update(rights="reviewed-authorized",evidence="synthetic approval")
        r=check(t,m);self.assertEqual(r["status"],"MACHINE_COVERAGE_COMPLETE_HUMAN_RELEASE_REVIEW_REQUIRED")
        self.assertFalse(r["legalReleaseAuthorization"]);self.assertFalse(r["releaseApproved"])
    def test_symlink_needs_review(self):
        t=with_tree({**self.tree,"files":[item("link",mode="120000")]});m=initial(t)
        m["files"][0].update(rights="reviewed-authorized",evidence="synthetic")
        self.assertEqual(check(t,m)["status"],"HOLD")
    def test_fabricated_tree_identity_refused(self):
        t=copy.deepcopy(self.tree);t["files"][0]["sha"]="3"*40
        with self.assertRaisesRegex(Invalid,"reconstructed Git tree"):
            check(t,self.m)
    def test_strict_snapshot_and_manifest_schema(self):
        for s,m in (({**self.tree,"extra":True},self.m),(self.tree,{**self.m,"extra":True})):
            with self.subTest(s=s,m=m),self.assertRaisesRegex(Invalid,"schema"):
                check(s,m)
        for s,m in ((copy.deepcopy(self.tree),self.m),(self.tree,copy.deepcopy(self.m))):
            if s is not self.tree:s["files"][0]["extra"]=True
            else:m["files"][0]["extra"]=True
            with self.assertRaisesRegex(Invalid,"row schema"):check(s,m)
    def test_tree_directory_collision(self):
        with self.assertRaisesRegex(Invalid,"collision"):
            tree_sha(index([item("foo"),item("foo/bar")]))
    def test_git_actual_tree_sorting_and_modes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);subprocess.run(["git","init","-q",tmp],check=True)
            for name in ("a/x","a.b","a0","z/é.txt"):
                p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(name)
            (root/"a0").chmod(0o755)
            (root/"sym").symlink_to("a.b")
            subprocess.run(["git","-C",tmp,"add","."],check=True)
            expected=subprocess.check_output(["git","-C",tmp,"write-tree"],text=True).strip()
            raw=subprocess.check_output(["git","-C",tmp,"ls-tree","-r","-l","-z",expected])
            rows=[]
            for row in raw.split(b"\0"):
                if not row:continue
                meta,path=row.split(b"\t",1);mode,kind,sha,size=meta.decode().split()
                self.assertEqual(kind,"blob")
                rows.append({"path":path.decode(),"mode":mode,"sha":sha,"size":int(size)})
            self.assertEqual(tree_sha(index(rows)),expected)

if __name__=="__main__":unittest.main()
