import json
import unittest
from relations import check, MAX_BYTES


def enc(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode()


def table(rows, kind="int64"):
    return enc({"columns": [{"name": "x", "type": kind}], "rows": rows})


def rel(kind, **kw):
    return {"kind": kind, **kw}


class Relations(unittest.TestCase):
    def status(self, p, **slots):
        return check(enc([p]), slots)[0][1]

    def test_membership_is_not_exact_selection(self):
        p = rel("membership", left="result1", right="source1", fields=["x"])
        source = table([[1], [2], [3]])
        # Independent exact task rule selects values > 1, not a subset in general.
        wrong = table([[1], [2]])
        wanted = [[2], [3]]
        self.assertNotEqual(json.loads(wrong)["rows"], wanted)
        self.assertEqual(self.status(p, source1=source, result1=wrong), "PASS")
        self.assertEqual(self.status(p, source1=source, result1=table(wanted)), "PASS")
        self.assertEqual(self.status(p, source1=source, result1=table([[1], [1]])), "FAIL")

    def test_typed_boolean_and_integer_distinct(self):
        p = rel("ordered_equal", left="result1", right="source1", fields=["x"])
        self.assertEqual(self.status(p, result1=table([[True]], "bool"), source1=table([[1]])), "FAIL")
        self.assertEqual(self.status(p, result1=table([[True]]), source1=table([[1]])), "UNKNOWN")

    def test_empty_schema_is_explicit(self):
        p = rel("schema", left="source1", right="result1")
        self.assertEqual(self.status(p, source1=table([]), result1=table([])), "PASS")
        self.assertEqual(self.status(p, source1=table([]), result1=table([], "null")), "FAIL")
        self.assertEqual(self.status(p, source1=b"[]", result1=table([])), "UNKNOWN")

    def test_exact_sum_int64_and_overflow(self):
        p = rel("sum_equal", left="source1", right="result1", left_field="x", right_field="x")
        self.assertEqual(self.status(p, source1=table([[7], [-4]]), result1=table([[3]])), "PASS")
        self.assertEqual(self.status(p, source1=table([[7], [-4]]), result1=table([[4]])), "FAIL")
        self.assertEqual(self.status(p, source1=table([[(1 << 63) - 1], [1]]), result1=table([[0]])), "UNKNOWN")
        self.assertEqual(self.status(p, source1=table([[1.0]]), result1=table([[1]])), "UNKNOWN")
        self.assertEqual(self.status(p, source1=table([["1"]], "string"), result1=table([[1]])), "UNKNOWN")

    def test_ordered_relation_narrower_than_unordered_task(self):
        p = rel("ordered_equal", left="result1", right="source1", fields=["x"])
        # Independent semantics allow unordered rows; ordered check is intentionally stricter.
        source, result = table([[1], [2]]), table([[2], [1]])
        self.assertEqual(sorted(json.loads(source)["rows"]), sorted(json.loads(result)["rows"]))
        self.assertEqual(self.status(p, source1=source, result1=result), "FAIL")

    def test_all_names_and_bounds(self):
        p = rel("presence", slot="result1", present=True)
        for bad in (b"x" * (MAX_BYTES + 1), b"\xff", "not bytes"):
            with self.subTest(bad=type(bad)), self.assertRaises(ValueError):
                self.status(p, result1=bad)
            with self.assertRaises(ValueError):
                self.status(p, result1=b"ok", source1=bad)
        with self.assertRaises(ValueError):
            self.status(p, result1=b"ok", **{"../../oops": b"x"})
        self.assertEqual(self.status(p, result1=b"x" * MAX_BYTES), "PASS")
        self.assertEqual(self.status(p, result1=b""), "PASS")

    def test_preserve_exact_bytes(self):
        p = rel("preserved", slot="result1", original="original1")
        self.assertEqual(self.status(p, result1=b"a\n", original1=b"a\n"), "PASS")
        self.assertEqual(self.status(p, result1=b"a\n", original1=b"a\r\n"), "FAIL")
        self.assertEqual(self.status(p, result1=None, original1=None), "FAIL")
        with self.assertRaises(ValueError):
            self.status(p, result1=b"x" * (MAX_BYTES+1), original1=b"x" * (MAX_BYTES+1))

    def test_invalid_tables_unknown(self):
        p = rel("count_equal", left="source1", right="result1")
        for bad in (b'{"columns":[],"columns":[],"rows":[]}', b"[" * 10,
                    table([[0]] * 513), table([["x" * 4097]], "string"),
                    table([[1 << 63]]), b'{"columns":[],"rows":[NaN]}',
                    b'{"columns":[{"name":"x","type":"string"}],"rows":[["\\ud800"]]}'):
            with self.subTest(bad=bad[:40]):
                self.assertEqual(self.status(p, source1=bad, result1=table([])), "UNKNOWN")

    def test_bad_contract_refused(self):
        bad = [b"[]", b"{}",
               enc([rel("presence", slot="result1", present=True)] * 17),
               enc([rel("presence", slot="result1", present=1)]),
               enc([rel("presence", slot="result1", present=True, answer="secret")]),
               b'[{"kind":"presence","kind":"presence","slot":"result1","present":true}]',
               b" " * 8193]
        for contract in bad:
            with self.subTest(contract=contract[:40]), self.assertRaises(ValueError):
                check(contract, {})

    def test_unique_count_empty_and_status_only(self):
        ps = [rel("unique", slot="result1", fields=["x"]),
              rel("count_equal", left="source1", right="result1"),
              rel("presence", slot="original1", present=False)]
        slots = {"source1": table([[1], [2]]), "result1": table([[9], [9]])}
        old = slots.copy()
        self.assertEqual(check(enc(ps), slots), (("unique", "FAIL"), ("count_equal", "PASS"), ("presence", "PASS")))
        self.assertEqual(slots, old)


if __name__ == "__main__":
    unittest.main()
