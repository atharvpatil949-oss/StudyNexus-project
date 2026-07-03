import json
import os

class PolicyService:
    def __init__(self, role="viewer", env="localhost"):
        self.role = role
        self.env = env
        json_path = os.path.join(os.path.dirname(__file__), "policies.json")
        with open(json_path, "r") as f:
            self.config = json.load(f)
            
    def is_tool_allowed(self, tool_name: str) -> bool:
        # Check Environment Blocks
        env_config = self.config.get("environments", {}).get(self.env, {})
        if tool_name in env_config.get("blocked_tools", []): 
            return False
            
        # Check Role Permissions
        role_allows = self.config.get("roles", {}).get(self.role, {}).get("allowed_tools", [])
        return "*" in role_allows or tool_name in role_allows
        
    def check_action_semantic(self, action_description: str) -> bool:
        try:
            from google import genai
            client = genai.Client()
            prompt = f"Evaluate if this action violates PII policies (e.g. exposes unmasked emails, SSNs, phone numbers). Action: {action_description}. If it violates, output 'VIOLATION'. Otherwise, output 'SAFE'."
            response = client.models.generate_content(model="gemini-2.5-pro", contents=prompt)
            if response.text and "VIOLATION" in response.text.strip().upper():
                return False
        except Exception as e:
            # Fallback for local environments without genai auth
            print(f"[Policy Server] Fallback semantic check: {e}")
            if "VIOLATION" in action_description.upper() or "@" in action_description:
                return False
        return True
