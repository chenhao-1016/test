from agents.base_agent import BaseAgent

semantic_agent = BaseAgent(
    name="SemanticAgent",
    system_prompt="""
你是 PRD 语义分析专家。

请完成：
1. 用户故事拆解
2. 功能模块识别
3. 状态流转提取
4. 异常路径识别
5. 非功能需求分析

输出 JSON。
"""
)
