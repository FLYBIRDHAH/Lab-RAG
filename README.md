## Lab-SafeGuard UI Launcher

统一入口通过 `main.py` 启动，可按环境变量切换前端引擎：

```bash
# Streamlit
UI_ENGINE=streamlit UI_PORT=8501 python3 main.py

# Chainlit
UI_ENGINE=chainlit UI_PORT=8001 python3 main.py
```

可选变量：
- `UI_HOST`：监听地址，默认 `0.0.0.0`
- `UI_DEBUG`：是否开启调试行为，默认 `false`
- `UI_USE_HYDE`：是否启用 HyDE，默认 `true`
- `UI_USE_VLLM`：是否启用 vLLM 模式，默认 `false`
