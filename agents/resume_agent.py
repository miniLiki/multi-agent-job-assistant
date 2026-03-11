from agents.base import BaseAgent


class ResumeAgent(BaseAgent):
    def run(self, resume_text: str, jd_analysis: str) -> str:
        system_prompt = "你是一个技术简历分析助手，请结合岗位要求，用简洁、专业的中文分析候选人简历。"
        user_prompt = f"""
请根据以下岗位分析结果和候选人简历，输出：
1. 匹配亮点
2. 主要短板
3. 一句话建议

【岗位分析】
{jd_analysis}

【候选人简历】
{resume_text}
"""
        return self.run_llm(system_prompt=system_prompt, user_prompt=user_prompt)