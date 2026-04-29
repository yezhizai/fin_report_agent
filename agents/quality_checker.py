class QualityCheckerAgent:
    def validate(self, report: dict) -> dict:
        """风控质检：检查必要字段和数据一致性"""
        issues = []
        required_fields = ["macro_data", "financials", "valuation", "risk_scan"]
        for field in required_fields:
            if field not in report or not report[field]:
                issues.append(f"缺失字段: {field}")

        # 模拟数据一致性检查
        if "financials" in report and report["financials"].get("revenue", 0) < 0:
            issues.append("收入数据异常")

        if not issues:
            return {"passed": True, "report": report}
        else:
            failed_tasks = [i.split(":")[1].strip() if ":" in i else i for i in issues]
            print(f"    [Checker] 发现问题: {issues}")
            return {
                "passed": False,
                "issues": issues,
                "failed_tasks": failed_tasks,
                "report": report
            }