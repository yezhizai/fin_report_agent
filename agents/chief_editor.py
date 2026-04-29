import json
from dataclasses import dataclass
from typing import List
from agents.data_collector import DataCollectorAgent
from agents.valuation import ValuationAgent
from agents.quality_checker import QualityCheckerAgent

@dataclass
class Subtask:
    name: str
    agent: str
    args: dict
    result: dict = None

class ChiefEditorAgent:
    def __init__(self):
        self.collector = DataCollectorAgent()
        self.valuer = ValuationAgent()
        self.checker = QualityCheckerAgent()

    def decompose_task(self, topic: str, company: str) -> List[Subtask]:
        """长链推理：将任务拆解为有序子任务"""
        return [
            Subtask("macro_data", "collector", {"query": topic}),
            Subtask("financials", "collector", {"company": company, "type": "statements"}),
            Subtask("valuation", "valuer", {"company": company, "method": "auto"}),
            Subtask("risk_scan", "collector", {"industry": topic}),
            Subtask("chart_generation", "valuer", {"financials": None})  # 依赖前序结果
        ]

    def execute(self, topic: str, company: str) -> dict:
        print(f"[ChiefEditor] 开始处理报告：{topic} - {company}")
        subtasks = self.decompose_task(topic, company)
        final_report = {}

        for st in subtasks:
            print(f"  -> 执行子任务: {st.name}")
            if st.agent == "collector":
                if st.name == "macro_data":
                    st.result = self.collector.get_macro_data(st.args["query"])
                elif st.name == "financials":
                    st.result = self.collector.get_financials(st.args["company"])
                elif st.name == "risk_scan":
                    st.result = self.collector.scan_risks(st.args["industry"])
            elif st.agent == "valuer":
                if st.name == "valuation":
                    # 依赖 financials 结果
                    financials = next((s.result for s in subtasks if s.name == "financials"), None)
                    st.result = self.valuer.valuate(company, financials)
                elif st.name == "chart_generation":
                    financials = next((s.result for s in subtasks if s.name == "financials"), None)
                    st.result = self.valuer.create_charts(financials)
            final_report[st.name] = st.result

        # 质量检查（闭环修正）
        print("  -> 执行质量检查...")
        checked = self.checker.validate(final_report)
        retries = 0
        while not checked["passed"] and retries < 2:
            print(f"    质检未通过：{checked['issues']}，尝试修正...")
            # 简化：重新执行失败的部分
            for issue_task in checked["failed_tasks"]:
                final_report[issue_task] = self.collector.retry(issue_task)
            checked = self.checker.validate(final_report)
            retries += 1

        print("[ChiefEditor] 报告生成完毕。")
        return checked["report"]