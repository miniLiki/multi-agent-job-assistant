from agents.base import BaseAgent


class JDAgent(BaseAgent):
    def run(self, jd_text: str) -> str:
        system_prompt = "你是一个岗位分析助手，请用简洁、专业的中文分析岗位JD。"
        user_prompt = f"""
请分析以下岗位JD，并输出：
1. 核心技能要求
2. 加分项
3. 一句话岗位画像

岗位JD：
{jd_text}
"""
        return self.run_llm(system_prompt=system_prompt, user_prompt=user_prompt)