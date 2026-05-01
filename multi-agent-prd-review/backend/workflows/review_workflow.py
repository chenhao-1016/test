from agents.semantic_agent import semantic_agent
from agents.conflict_agent import conflict_agent
from agents.risk_agent import risk_agent
from agents.report_agent import report_agent

class ReviewWorkflow:
    def run(self, prd_content):
        semantic_result = semantic_agent.run(prd_content)

        conflict_result = conflict_agent.run(
            f"""
PRD:
{prd_content}

语义结果:
{semantic_result}
"""
        )

        risk_result = risk_agent.run(
            f"""
PRD:
{prd_content}

语义结果:
{semantic_result}
"""
        )

        final_report = report_agent.run(
            f"""
语义分析:
{semantic_result}

冲突分析:
{conflict_result}

风险分析:
{risk_result}
"""
        )

        return {
            "semantic": semantic_result,
            "conflict": conflict_result,
            "risk": risk_result,
            "report": final_report
        }
