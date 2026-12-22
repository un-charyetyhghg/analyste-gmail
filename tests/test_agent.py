import unittest

import main


class AgentConfigTest(unittest.TestCase):
    def test_agent_name(self):
        self.assertEqual(main.agent.name, "analyste-gmail")

    def test_gmail_connector(self):
        self.assertEqual(main.gmail_connector.connector_name, "gmail")

    def test_read_tools_are_allowed(self):
        rule = next(
            rule for rule in main.permission_policy.rules if rule.decision == "allow"
        )
        self.assertIn("*search_threads", rule.tools)
        self.assertIn("*get_thread", rule.tools)

    def test_sending_requires_approval(self):
        rule = next(
            rule for rule in main.permission_policy.rules if "*send_email" in rule.tools
        )
        self.assertEqual(rule.decision, "ask")

    def test_label_changes_are_denied(self):
        rule = next(
            rule for rule in main.permission_policy.rules if rule.decision == "deny"
        )
        self.assertIn("*delete_label", rule.tools)


if __name__ == "__main__":
    unittest.main()
