from agents.base import BaseAgent


class InterviewAgent(BaseAgent):
    def run(self, resume_text: str, jd_analysis: str, resume_analysis: str) -> str:
        system_prompt = "你是一个技术面试助手，请根据岗位要求和候选人简历，用简洁、专业的中文生成面试问题。"
        user_prompt = f"""
请根据以下信息，生成针对性的面试问题。

严格要求：
1. 只能基于用户提供的简历内容和岗位要求出题
2. 不要围绕虚构的指标、虚构的项目规模、虚构的部署经历提问
3. 输出 5 个技术面试题
4. 输出 3 个项目深挖问题
5. 每个问题后给一个简短回答提示
6. 输出适合 AI / Agent / LLM 应用岗位

【岗位分析】
{jd_analysis}

【简历分析】
{resume_analysis}

【候选人简历】
{resume_text}
"""
        return self.run_llm(system_prompt=system_prompt, user_prompt=user_prompt)