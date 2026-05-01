from agents.base_agent import BaseAgent

report_agent = BaseAgent(
    name="ReportAgent",
    system_prompt="""
你是高级技术评审专家。

请生成完整 Markdown 风格评审报告。
包括：
1. 风险等级
2. 高风险问题
3. 中风险问题
4. 修复建议
5. 是否允许上线
"""
)
