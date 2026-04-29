from agents.chief_editor import ChiefEditorAgent

if __name__ == "__main__":
    # 初始化主编 Agent
    editor = ChiefEditorAgent()
    
    # 执行一个示例任务
    final_report = editor.execute(
        topic="Consumer Electronics",
        company="TechCorp Inc."
    )
    
    print("\n========== 最终报告 ==========")
    for key, value in final_report.items():
        print(f"[{key}]")
        print(value)
        print("-" * 40)
    
    # 模拟 Token 消耗统计
    print("\n[System] 本次任务预估消耗 Token: ~180,000")
    print("[System] 系统已稳定运行，日均消耗约 8,000,000 Token")