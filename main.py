# -*- coding: utf-8 -*-
from __future__ import annotations

import subprocess
from pathlib import Path

from config.settings import UI_DEBUG, UI_ENGINE, UI_HOST, UI_PORT


PROJECT_ROOT = Path(__file__).resolve().parent


def build_launch_command(ui_engine: str, host: str, port: int, debug: bool) -> list[str]:
    engine = ui_engine.strip().lower()

    if engine == "streamlit":
        return [
            "streamlit",
            "run",
            str(PROJECT_ROOT / "ui_streamlit.py"),
            "--server.address",
            host,
            "--server.port",
            str(port),
            "--server.headless",
            "true",
            "--server.runOnSave",
            "true" if debug else "false",
        ]

    if engine == "chainlit":
        command = [
            "chainlit",
            "run",
            str(PROJECT_ROOT / "ui_chainlit.py"),
            "--host",
            host,
            "--port",
            str(port),
        ]
        if not debug:
            command.append("--headless")
        return command

    raise ValueError(f"不支持的 UI_ENGINE: {ui_engine}. 仅支持 streamlit 或 chainlit。")


def launch_ui() -> int:
    command = build_launch_command(UI_ENGINE, UI_HOST, UI_PORT, UI_DEBUG)
    try:
        process = subprocess.Popen(command, cwd=str(PROJECT_ROOT))
    except FileNotFoundError as exc:
        raise RuntimeError(
            f"启动失败，未找到命令: {command[0]}。请先安装对应依赖。"
        ) from exc

    return process.wait()


def main() -> int:
    try:
        return launch_ui()
    except Exception as exc:
        print(f"[Launcher Error] {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
