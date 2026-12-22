import unittest
from mock_ai import generate_learning_content


class NexPhaseTests(unittest.TestCase):
    def test_supports_all_four_vark_profiles(self):
        syllabus = "Unit 1: Core Java\nOOP, Collections, Exception Handling"
        for style in ("visual", "audio", "reading", "kinesthetic"):
            output = generate_learning_content(syllabus, style)
            self.assertIn(f"[{style.upper()} MODE]", output)
            self.assertIn("Collections", output)

    def test_handles_plain_syllabus_without_unit_keyword(self):
        output = generate_learning_content("Spring Boot REST API, React Hooks, SQL Joins", "kinesthetic")
        self.assertIn("[KINESTHETIC MODE]", output)
        self.assertIn("Spring Boot REST API", output)
        self.assertIn("React Hooks", output)

    def test_empty_input_returns_helpful_prompt(self):
        output = generate_learning_content("   ", "reading")
        self.assertIn("Please paste a syllabus", output)


if __name__ == "__main__":
    unittest.main()
