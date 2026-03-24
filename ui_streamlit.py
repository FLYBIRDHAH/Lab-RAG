# -*- coding: utf-8 -*-
from __future__ import annotations
from src.retriever.advanced_bm25 import AdvancedBM25
import __main__
__main__.AdvancedBM25 = AdvancedBM25
import time
from pathlib import Path
from typing import Any, Dict

import streamlit as st

from config.settings import UI_USE_HYDE, UI_USE_VLLM
from src.core.rag_engine import RAGEngine
from src.core.ui_mapper import map_exception_for_ui, map_rag_result_for_ui


def _init_engine() -> RAGEngine:
    if "rag_engine" not in st.session_state:
        st.session_state.rag_engine = RAGEngine(use_hyde=UI_USE_HYDE, use_vllm=UI_USE_VLLM)
    return st.session_state.rag_engine


def _init_messages() -> list[Dict[str, Any]]:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    return st.session_state.messages


def _render_images(images: list[str]) -> None:
    for image in images:
        image_path = Path(image)
        if image.startswith(("http://", "https://")) or image_path.exists():
            st.image(image, use_container_width=True)
        else:
            st.caption(f"图片路径不存在：{image}")


def _render_history(messages: list[Dict[str, Any]]) -> None:
    for message in messages:
        role = message.get("role", "assistant")
        with st.chat_message(role):
            if role == "user":
                st.markdown(message.get("content", ""))
                continue

            st.markdown(message.get("answer_text", "无答案"))
            st.caption(message.get("citations_label", "未标注页码"))
            _render_images(message.get("related_images", []))


def _typewriter_output(text: str, delay: float = 0.012) -> None:
    placeholder = st.empty()
    buffer = []
    for char in text:
        buffer.append(char)
        placeholder.markdown("".join(buffer))
        time.sleep(delay)


def main() -> None:
    st.set_page_config(page_title="Lab SafeGuard Chat", page_icon="🧪", layout="wide")
    st.title("微电子工艺实验室安全手册问答")

    engine = _init_engine()
    messages = _init_messages()
    _render_history(messages)

    user_input = st.chat_input("请输入安全相关问题")
    if not user_input:
        return

    messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("正在检索并生成答案..."):
            try:
                raw_result = engine.process_query(user_input)
                payload = map_rag_result_for_ui(raw_result)
            except Exception as exc:
                payload = map_exception_for_ui(exc)

        _typewriter_output(payload["answer_text"])
        st.caption(payload["citations_label"])
        _render_images(payload["related_images"])

    messages.append({"role": "assistant", **payload})


if __name__ == "__main__":
    main()
