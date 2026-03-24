# -*- coding: utf-8 -*-
from __future__ import annotations
from src.retriever.advanced_bm25 import AdvancedBM25
import __main__
__main__.AdvancedBM25 = AdvancedBM25
import asyncio
from pathlib import Path

import chainlit as cl

from config.settings import UI_USE_HYDE, UI_USE_VLLM
from src.core.rag_engine import RAGEngine
from src.core.ui_mapper import map_exception_for_ui, map_rag_result_for_ui


def _build_engine() -> RAGEngine:
    return RAGEngine(use_hyde=UI_USE_HYDE, use_vllm=UI_USE_VLLM)


@cl.on_chat_start
async def on_chat_start() -> None:
    cl.user_session.set("rag_engine", _build_engine())
    await cl.Message(content="已连接实验室安全知识库，请输入你的问题。").send()


@cl.on_message
async def on_message(message: cl.Message) -> None:
    engine = cl.user_session.get("rag_engine")
    if engine is None:
        engine = _build_engine()
        cl.user_session.set("rag_engine", engine)

    try:
        raw_result = await asyncio.to_thread(engine.process_query, message.content)
        payload = map_rag_result_for_ui(raw_result)
    except Exception as exc:
        payload = map_exception_for_ui(exc)

    await cl.Message(content=payload["answer_text"]).send()
    await cl.Message(content=payload["citations_label"]).send()

    elements = []
    for idx, image in enumerate(payload["related_images"], start=1):
        image_path = Path(image)
        if image.startswith(("http://", "https://")):
            elements.append(cl.Image(name=f"参考图片{idx}", url=image, display="inline"))
        elif image_path.exists():
            elements.append(cl.Image(name=f"参考图片{idx}", path=image, display="inline"))

    if elements:
        await cl.Message(content="相关图片：", elements=elements).send()
