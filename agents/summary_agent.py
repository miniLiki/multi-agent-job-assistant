from agents.base import BaseAgent


class SummaryAgent(BaseAgent):
    def run(
        self,
        jd_analysis: str,
        resume_analysis: str,
        rewrite_result: str,
        interview_result: str,
    ) -> str:
        system_prompt = "你是一个求职总结助手，请根据前面的分析结果，用简洁、清晰、专业的中文输出最终总结。"
        user_prompt = f"""
请根据以下结果，输出最终求职建议。

严格要求：
1. 只能基于已有分析结果总结，不要补充任何原始输入中没有的新事实
2. 不要编造项目成绩、业务规模、用户量、部署平台、量化指标
3. 输出总体匹配结论
4. 输出最值得保留的亮点
5. 输出最需要改进的 3 项内容
6. 输出下一步行动建议
7. 表达清晰，适合直接给候选人阅读

【岗位分析】
{jd_analysis}

【简历分析】
{resume_analysis}

【项目改写】
{rewrite_result}

【面试题】
{interview_result}
"""
        return self.run_llm(system_prompt=system_prompt, user_prompt=user_prompt)