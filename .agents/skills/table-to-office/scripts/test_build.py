import tempfile
import unittest
from pathlib import Path
from build import build, read


class Office(unittest.TestCase):
    def test_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = (Path(__file__).resolve().parents[1] / "assets/demo.csv",
                    Path(tmp) / "new", "Visits per day", "Sample log")
            build(*args)
            with self.assertRaises(FileExistsError):
                build(*args)

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.csv"
            for bad in ["=SUM(A1),2,id", "x,nan,id", "x,2,@foo", "x,2,id\nx,3,id2"]:
                p.write_text("category,value,source_row_id\n" + bad)
                with self.assertRaises(ValueError):
                    read(p)


if __name__ == "__main__":
    unittest.main()
