from agents.base import BaseAgent


class RewriteAgent(BaseAgent):
    def run(self, resume_text: str, jd_analysis: str, resume_analysis: str) -> str:
        system_prompt = "你是一个技术简历优化助手，请根据岗位需求和简历分析结果，用简洁、专业、真实的中文改写候选人的项目经历。"

        user_prompt = f"""
请根据以下信息，改写候选人的项目经历。

严格要求：
1. 只能基于用户提供的简历内容改写，不能虚构任何经历
2. 不能编造数字、指标、准确率、召回率、响应时间、用户量、部署平台、业务规模、奖项结果
3. 如果原始简历没有提供量化结果，就不要补充量化结果
4. 输出必须符合真实简历风格，表达具体但不能造假
5. 更贴近 AI / Agent / LLM 应用岗位
6. 突出业务场景、技术栈、动作和结果；如果没有明确结果，只写“完成了什么”

【岗位分析】
{jd_analysis}

【简历分析】
{resume_analysis}

【原始简历】
{resume_text}

请直接输出改写后的项目经历内容。
"""
        return self.run_llm(system_prompt=system_prompt, user_prompt=user_prompt)