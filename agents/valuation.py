from tools.api_mock import generate_chart_data

class ValuationAgent:
    def valuate(self, company: str, financials: dict = None) -> dict:
        """估值建模：自动选择方法并展示推理链"""
        print(f"    [Valuation] 对 {company} 进行估值...")
        if financials and financials.get("debt_to_equity", 0) < 0.5:
            method = "DCF"
            reasoning = "低杠杆，现金流稳定，适用DCF模型"
        else:
            method = "Comparable Company Analysis"
            reasoning = "杠杆偏高，更依赖市场相对估值"
        fcf = financials.get("free_cash_flow", 0) if financials else 0
        value = fcf * 12 if method == "DCF" else fcf * 8
        print(f"      推理：{reasoning} -> 估值结果: ${value:,.0f}")
        return {
            "method": method,
            "reasoning": reasoning,
            "estimated_value": value,
            "currency": "USD"
        }

    def create_charts(self, financials: dict) -> str:
        """根据财报数据生成图表"""
        revenue = financials.get("revenue", 0) if financials else 0
        net_income = financials.get("net_income", 0) if financials else 0
        print(f"    [Valuation] 生成图表...")
        return generate_chart_data([revenue, net_income], "bar")