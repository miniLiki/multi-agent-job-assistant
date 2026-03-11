# 多 Agent 求职助手

一个基于 LLM 的多 Agent 求职助手原型，支持岗位分析、简历分析、项目改写、面试题生成和总结建议。

## 功能模块

- JDAgent：岗位分析
- ResumeAgent：简历匹配分析
- RewriteAgent：项目改写
- InterviewAgent：面试题生成
- SummaryAgent：最终总结

## 技术栈

- Python
- FastAPI
- Streamlit
- Requests
- Hugging Face Inference API
- Prompt Engineering

## 项目结构

```text
job-agent-assistant/
├─ app.py
├─ requirements.txt
├─ .env.example
├─ .gitignore
├─ agents/
│  ├─ base.py
│  ├─ jd_agent.py
│  ├─ resume_agent.py
│  ├─ rewrite_agent.py
│  ├─ interview_agent.py
│  └─ summary_agent.py
├─ services/
│  └─ llm.py
└─ ui/
   └─ streamlit_app.py
```

## 运行方式

1.  **创建虚拟环境并安装依赖**
    ```bash
    uv venv
    source .venv/bin/activate
    uv pip install -r requirements.txt
    ```

2.  **配置环境变量**
    复制 `.env.example` 为 `.env`，并填入你自己的 API 配置。

3.  **启动后端**
    ```bash
    uvicorn app:app --reload
    ```

4.  **启动前端**
    ```bash
    streamlit run ui/streamlit_app.py
    ```
## 项目说明

该项目目前为本地原型版本，重点在于多 Agent 流程设计、前后端联调和 LLM 应用落地。后续可继续扩展 PDF 简历上传、历史记录保存、评分机制等功能。

