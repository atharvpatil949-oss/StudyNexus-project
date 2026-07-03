from mcp_server import MockMCPServer
from policy_server import PolicyService
from context_resolver import resolve_context
from ui_generator import generate_calendar_dashboard
import json

class ConciergeAgent:
    def __init__(self, role="viewer"):
        self.server = MockMCPServer()
        self.policy = PolicyService(role=role)
    
    def generate_error_ui(self, message):
        return {
            "version": "v0.9",
            "updateComponents": {
                "surfaceId": "main",
                "components": [
                    {"id": "root", "component": "Column", "children": ["err_card"]},
                    {"id": "err_card", "component": "Card", "children": ["err_title", "err_msg"]},
                    {"id": "err_title", "component": "Text", "text": "Security Intercept", "variant": "h2"},
                    {"id": "err_msg", "component": "Text", "text": message}
                ]
            }
        }

    def execute(self, action_intent, tool_name, kwargs):
        # 1. Context Hygiene
        for k, v in kwargs.items():
            if isinstance(v, str):
                kwargs[k] = resolve_context(v)
        
        # 2. Structural Gating
        if not self.policy.is_tool_allowed(tool_name):
            return self.generate_error_ui(f"Policy Violation: Tool '{tool_name}' is blocked.")
            
        # 3. Semantic Gating
        if not self.policy.check_action_semantic(action_intent):
            return self.generate_error_ui("Policy Violation: Semantic check failed. Unmasked PII or unsafe action detected.")
            
        # 4. Execute
        if tool_name == "get_daily_dashboard":
            ui_state = kwargs.get("ui_state", {})
            tasks = self.server.call_tool("query_tasks", {})
            events = self.server.call_tool("query_timetable", {})
            
            month = ui_state.get("month_select", "06")
            year = ui_state.get("year_select", "2026")
            vacant = self.server.call_tool("query_vacant_classrooms", {"date": f"{year}-{month}"})
            syllabus = self.server.call_tool("query_syllabus", {})
            exams = self.server.call_tool("query_exams", {})
            grades = self.server.call_tool("query_grades", {})
            return generate_calendar_dashboard(tasks, events, vacant, syllabus, exams, grades, ui_state)
            
        return self.server.call_tool(tool_name, kwargs)

if __name__ == "__main__":
    agent = ConciergeAgent(role="admin")
    
    # Example 1: Add a task safely
    print("--- Adding Task ---")
    res = agent.execute("Adding a new grocery task", "add_task", {"title": "Buy [[ITEM]]", "description": "Weekly groceries"})
    print(res)
    
    # Example 2: Blocked by Policy
    print("\n--- Testing PII Block ---")
    res2 = agent.execute("Sending email to VIOLATION@gmail.com", "add_task", {"title": "Email user"})
    print(res2)
    
    # Example 3: Get A2UI Dashboard
    print("\n--- A2UI Dashboard ---")
    dashboard = agent.execute("View dashboard", "get_daily_dashboard", {})
    print(json.dumps(dashboard, indent=2))
