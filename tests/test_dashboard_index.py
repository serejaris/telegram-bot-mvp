import inspect
import re
import unittest

from app import models


class DashboardIndexTest(unittest.TestCase):
    def test_last_message_lookup_has_matching_index(self):
        query = " ".join(inspect.getsource(models.get_dashboard_data).split())
        self.assertIn("WHERE m.chat_id = %s AND m.text IS NOT NULL ORDER BY m.sent_at DESC LIMIT 1", query)
        self.assertRegex(
            models.CREATE_TABLES_SQL,
            re.escape("ON messages(chat_id, sent_at DESC) WHERE text IS NOT NULL;"),
        )


if __name__ == "__main__":
    unittest.main()
