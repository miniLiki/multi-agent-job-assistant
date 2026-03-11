from fastapi import FastAPI
from pydantic import BaseModel

from agents.jd_agent import JDAgent
from agents.resume_agent import ResumeAgent
from agents.rewrite_agent import RewriteAgent
from agents.interview_agent import InterviewAgent
from agents.summary_agent import SummaryAgent

app = FastAPI(title="Multi-Agent Job Assistant")

jd_agent = JDAgent()
resume_agent = ResumeAgent()
rewrite_agent = RewriteAgent()
interview_agent = InterviewAgent()
summary_agent = SummaryAgent()


class AnalyzeRequest(BaseModel):
    resume_text: str
    jd_text: str


@app.get("/")
def health():
    return {"status": "ok", "message": "后端启动成功"}


@app.post("/analyze")
def analyze(req: AnalyzeRequest):
    jd_result = jd_agent.run(req.jd_text)
    resume_result = resume_agent.run(req.resume_text, jd_result)
    rewrite_result = rewrite_agent.run(req.resume_text, jd_result, resume_result)
    interview_result = interview_agent.run(req.resume_text, jd_result, resume_result)
    summary_result = summary_agent.run(
        jd_analysis=jd_result,
        resume_analysis=resume_result,
        rewrite_result=rewrite_result,
        interview_result=interview_result,
    )

    return {
        "message": "全部 Agent 调用成功",
        "jd_analysis": jd_result,
        "resume_analysis": resume_result,
        "rewrite_result": rewrite_result,
        "interview_result": interview_result,
        "summary_result": summary_result,
    }