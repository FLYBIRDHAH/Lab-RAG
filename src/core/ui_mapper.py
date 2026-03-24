# -*- coding: utf-8 -*-
from __future__ import annotations

from typing import Any, Dict, Iterable, List, Mapping


def _normalize_pages(value: Any) -> List[int]:
    if not isinstance(value, Iterable) or isinstance(value, (str, bytes)):
        return []

    pages = set()
    for item in value:
        try:
            page = int(item)
        except (TypeError, ValueError):
            continue
        if page >= 0:
            pages.add(page)
    return sorted(pages)


def _normalize_images(value: Any) -> List[str]:
    if not isinstance(value, Iterable) or isinstance(value, (str, bytes)):
        return []

    dedup = []
    seen = set()
    for item in value:
        if not isinstance(item, str):
            continue
        path = item.strip()
        if not path or path in seen:
            continue
        seen.add(path)
        dedup.append(path)
    return dedup


def map_rag_result_for_ui(result: Mapping[str, Any] | None) -> Dict[str, Any]:
    answer = ""
    cite_pages: List[int] = []
    related_images: List[str] = []

    if isinstance(result, Mapping):
        raw_answer = result.get("answer", "")
        answer = raw_answer.strip() if isinstance(raw_answer, str) else ""
        cite_pages = _normalize_pages(result.get("cite_pages", []))
        related_images = _normalize_images(result.get("related_images", []))

    if not answer:
        answer = "无答案"

    citations_label = "未标注页码"
    if cite_pages:
        citations_label = "参考页码：" + ", ".join(str(page) for page in cite_pages)

    return {
        "answer_text": answer,
        "cite_pages": cite_pages,
        "related_images": related_images,
        "citations_label": citations_label,
    }


def map_exception_for_ui(exc: Exception) -> Dict[str, Any]:
    return {
        "answer_text": f"系统处理失败：{exc}",
        "cite_pages": [],
        "related_images": [],
        "citations_label": "未标注页码",
    }
