import pickle
import os
import sys
import jieba
from langchain_community.retrievers import BM25Retriever

# 退三步，直达项目根目录 
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from config.settings import INDEX_PATH

class AdvancedBM25:
    def __init__(self, index_path=INDEX_PATH):
        self.index_path = os.fspath(index_path)
        self.retriever = None  # 初始为空，由 load 或 build 赋值

    def load(self):
        """展厅模式：仅负责加载已有的索引"""
        if not os.path.exists(self.index_path):
            raise FileNotFoundError(f"找不到 BM25 索引文件: {self.index_path}，请先运行 build_index.py")
        
        print("⚡ 正在加载本地高级 BM25 索引...")
        with open(self.index_path, 'rb') as f:
            self.retriever = pickle.load(f)
        # 恢复自定义的分词函数
        self.retriever.preprocess_func = self.jieba_tokenize

    def build_and_save(self, docs):
        """工厂模式：仅负责构建和保存索引"""
        print("⚙️ 正在使用 Jieba 构建高级 BM25 索引...")
        self.retriever = BM25Retriever.from_documents(docs, preprocess_func=self.jieba_tokenize)
        
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        with open(self.index_path, 'wb') as f:
            pickle.dump(self.retriever, f)
        print("💾 BM25 索引已保存到硬盘！")

    def jieba_tokenize(self, text: str):
        # 接入 Jieba 词库
        return [t for t in jieba.lcut(text) if len(t.strip()) > 0]

    def search(self, query: str, k=5):
        if self.retriever is None:
            raise ValueError("⚠️ BM25 索引未初始化，请先调用 load()！")
        self.retriever.k = k
        return self.retriever.invoke(query)
    # ================= 测试代码 =================
if __name__ == "__main__":
    print("--- 🔧 开始高级 BM25 模块测试 ---")
    
    # 初始化（它会自动找 pkl 文件或者重新建索引）
    try:
        bm25 = AdvancedBM25()
        
        # 模拟用户提问
        test_query = "深紫外光刻的标准流程是什么？"
        print(f"\n🔍 正在检索问题: '{test_query}'")
        
        # 执行检索
        results = bm25.search(test_query, k=2)
        
        for i, doc in enumerate(results):
            print(f"\n[匹配结果 {i+1}]")
            print(f"页码: {doc.metadata.get('page', '未知')}")
            print(f"内容: {doc.page_content[:150]}...")
            
    except FileNotFoundError:
        print("❌ 找不到 split_docs.pkl 文件，请先运行你的 data_pipeline.py 噢！")
