import unittest

import summarize


class PromptTest(unittest.TestCase):
    def test_prompt_has_the_ticket(self):
        messages = summarize.prompt_for("printer on fire")
        self.assertEqual(messages[-1]["content"], "printer on fire")
        self.assertEqual(len(messages), 2)


if __name__ == "__main__":
    unittest.main()
