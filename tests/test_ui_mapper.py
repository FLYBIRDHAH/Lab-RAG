import unittest

from src.core.ui_mapper import map_exception_for_ui, map_rag_result_for_ui


class UIMapperTests(unittest.TestCase):
    def test_map_full_result(self):
        payload = map_rag_result_for_ui(
            {
                "answer": "请佩戴护目镜并在通风橱内操作。【1】",
                "cite_pages": [8, "3", 8, -1, "x"],
                "related_images": ["img/a.png", "img/a.png", " ", None],
            }
        )

        self.assertEqual(payload["answer_text"], "请佩戴护目镜并在通风橱内操作。【1】")
        self.assertEqual(payload["cite_pages"], [3, 8])
        self.assertEqual(payload["related_images"], ["img/a.png"])
        self.assertEqual(payload["citations_label"], "参考页码：3, 8")

    def test_map_empty_result(self):
        payload = map_rag_result_for_ui({"answer": "", "cite_pages": [], "related_images": []})
        self.assertEqual(payload["answer_text"], "无答案")
        self.assertEqual(payload["cite_pages"], [])
        self.assertEqual(payload["related_images"], [])
        self.assertEqual(payload["citations_label"], "未标注页码")

    def test_map_exception(self):
        payload = map_exception_for_ui(RuntimeError("network timeout"))
        self.assertIn("系统处理失败：network timeout", payload["answer_text"])
        self.assertEqual(payload["cite_pages"], [])
        self.assertEqual(payload["related_images"], [])
        self.assertEqual(payload["citations_label"], "未标注页码")


if __name__ == "__main__":
    unittest.main()
