import unittest

from worker.workflows.gmail_triage import (
    GmailTriageInput,
    alert_action,
    build_alert,
    merge_important_messages,
    message_summaries,
)


class WorkflowHelpersTest(unittest.TestCase):
    def test_input_defaults_to_dry_run(self):
        params = GmailTriageInput(recipient="alice@example.com")
        self.assertTrue(params.dry_run)
        self.assertEqual(params.query, "newer_than:15m in:inbox")
        self.assertEqual(params.page_size, 10)

    def test_message_summaries_flatten_threads(self):
        threads = [
            {
                "id": "thread-1",
                "messages": [
                    {
                        "id": "message-1",
                        "subject": "Urgent",
                        "sender": "boss@example.com",
                        "date": "2026-01-01T10:00:00Z",
                        "snippet": "Réponse attendue",
                        "plaintextBody": "Contenu complet",
                    }
                ],
            }
        ]
        summaries = message_summaries(threads)
        self.assertEqual(len(summaries), 1)
        self.assertEqual(summaries[0]["id"], "message-1")
        self.assertEqual(summaries[0]["threadId"], "thread-1")
        self.assertNotIn("plaintextBody", summaries[0])

    def test_merge_keeps_only_classified_messages(self):
        messages = [{"id": "message-1"}, {"id": "message-2"}]
        classification = [
            {"id": "message-1", "reason": "Échéance proche"},
            {"id": "message-inconnu", "reason": "Ignore"},
        ]
        important = merge_important_messages(messages, classification)
        self.assertEqual(len(important), 1)
        self.assertEqual(important[0]["id"], "message-1")
        self.assertEqual(important[0]["reason"], "Échéance proche")

    def test_alert_is_deterministic_and_contains_reason(self):
        messages = [
            {
                "id": "message-1",
                "subject": "Urgent",
                "sender": "boss@example.com",
                "date": "2026-01-01T10:00:00Z",
                "reason": "Échéance proche",
            }
        ]
        first_subject, first_body = build_alert(messages)
        second_subject, second_body = build_alert(messages)
        self.assertEqual(first_subject, second_subject)
        self.assertEqual(first_body, second_body)
        self.assertIn("Échéance proche", first_body)
        self.assertIn(first_subject.rsplit(" ", 1)[-1], first_body)

    def test_dry_run_skips_send(self):
        self.assertEqual(alert_action([{"id": "message-1"}], True), "dry_run")

    def test_send_when_not_dry_run(self):
        self.assertEqual(alert_action([{"id": "message-1"}], False), "send")

    def test_no_action_without_important_messages(self):
        self.assertIsNone(alert_action([], True))
        self.assertIsNone(alert_action([], False))


if __name__ == "__main__":
    unittest.main()
