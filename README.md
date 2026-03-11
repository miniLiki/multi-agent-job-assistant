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


