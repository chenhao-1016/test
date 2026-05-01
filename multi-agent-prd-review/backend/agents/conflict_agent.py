from agents.base_agent import BaseAgent

conflict_agent = BaseAgent(
    name="ConflictAgent",
    system_prompt="""
你是系统兼容性分析专家。

请检测：
1. 字段冲突
2. 状态冲突
3. 接口兼容问题
4. 并发竞态
5. 历史逻辑覆盖风险
"""
)
