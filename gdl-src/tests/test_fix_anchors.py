import unittest

from fix_anchors import resolve

FILE = "docs/reference-guide/request-options.md"
IDS = {"MEP_ROUTE_ATTRIBUTES_gdlrequest", "AC_FRAMEWIDTH_gdlglobal"}
ELSEWHERE = {"docs/reference-guide/marker-parameters-detail.md": {"MARKER_HEAD_ANGLE_gdlglobal"}}


class ResolveTest(unittest.TestCase):
    def resolve(self, fragment, ids=IDS, others=None):
        return resolve(fragment, ids, {FILE: ids, **(others or {})}, FILE)

    def test_docbook_suffix_is_mapped_to_generated_anchor(self):
        self.assertEqual(self.resolve("MEP_ROUTE_ATTRIBUTES_request"), (FILE, "MEP_ROUTE_ATTRIBUTES_gdlrequest"))

    def test_escaped_underscores_and_case_are_normalised(self):
        self.assertEqual(self.resolve("MEP&#95;ROUTE&#95;ATTRIBUTES&#95;request"), (FILE, "MEP_ROUTE_ATTRIBUTES_gdlrequest"))
        self.assertEqual(self.resolve("ac_frameWidth_gdlglobal"), (FILE, "AC_FRAMEWIDTH_gdlglobal"))

    def test_anchor_moved_to_another_page(self):
        file, anchor = self.resolve("MARKER_HEAD_ANGLE_gdlglobal", others=ELSEWHERE)
        self.assertEqual((file, anchor), ("docs/reference-guide/marker-parameters-detail.md", "MARKER_HEAD_ANGLE_gdlglobal"))

    def test_unknown_anchor_is_not_resolved(self):
        self.assertIsNone(self.resolve("DOES_NOT_EXIST_request"))


if __name__ == "__main__":
    unittest.main()
