import sys
import types
import unittest


def _install_stub_modules() -> None:
    """Install minimal stubs so importing RAGEngine does not require heavy deps."""

    class Dummy:
        def __init__(self, *args, **kwargs):
            pass

    class DummyMongo:
        @staticmethod
        def close():
            return None

    stubs = {
        "src.retriever.advanced_bm25": {"AdvancedBM25": Dummy},
        "src.retriever.milvus_retriever": {"TeslaMilvusRetriever": Dummy},
        "src.reranker.bge_m3_reranker": {"BGEM3Reranker": Dummy},
        "src.llm.llm_client": {"LLMClient": Dummy},
        "src.llm.hyde_client": {"LLMHydeClient": Dummy},
        "src.database.mongodb_manager": {"TeslaMongoManager": DummyMongo},
    }

    for module_name, attrs in stubs.items():
        module = types.ModuleType(module_name)
        for key, value in attrs.items():
            setattr(module, key, value)
        sys.modules[module_name] = module


_install_stub_modules()
from src.core.rag_engine import RAGEngine


class CitationParseTests(unittest.TestCase):
    def test_square_brackets_with_l_typo(self):
        text = "引用来源【[l], [2], [3]】"
        self.assertEqual(RAGEngine._extract_cited_indices(text, 5), {0, 1, 2})

    def test_parentheses_with_l_typo(self):
        text = "引用来源【(l), (2), (3)】"
        self.assertEqual(RAGEngine._extract_cited_indices(text, 5), {0, 1, 2})

    def test_plain_numeric_format_still_works(self):
        text = "引用来源【1, 2, 3】"
        self.assertEqual(RAGEngine._extract_cited_indices(text, 5), {0, 1, 2})

    def test_out_of_range_index_is_ignored(self):
        text = "引用来源【[9], [2]】"
        self.assertEqual(RAGEngine._extract_cited_indices(text, 5), {1})

    def test_invalid_tokens_are_ignored(self):
        text = "引用来源【[x], [y]】"
        self.assertEqual(RAGEngine._extract_cited_indices(text, 5), set())


if __name__ == "__main__":
    unittest.main()
