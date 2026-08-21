import unittest

from src.analyzer import analyze_password


class TestPasswordAnalyzer(unittest.TestCase):

    def test_empty_password(self):
        result = analyze_password("")

        self.assertEqual(result["score"], 0)
        self.assertEqual(result["strength"], "Very Weak")
    
    def test_weak_password(self):
        result = analyze_password("abc")
        self.assertEqual(result["strength"], "Very Weak")
    
    def test_common_password(self):
        result = analyze_password("password")

        self.assertIn(
            "Avoid using common or easily guessable passwords.",
            result["suggestions"]
        )

    def test_strong_password(self):
        result = analyze_password("MySecure@Password123")

        self.assertIn(
            result["strength"],
            ["Strong", "Very Strong"]
        )
    def test_sequential_password(self):
        result = analyze_password("Abcd1234@")
        
        self.assertIn(
            "Avoid predictable sequential patterns such as 1234 or abcd.",
            result["suggestions"]
        )

        self.assertTrue(result["checks"]["uppercase"])
        self.assertTrue(result["checks"]["lowercase"])
        self.assertTrue(result["checks"]["numbers"])
        self.assertTrue(result["checks"]["special_characters"])


if __name__ == "__main__":
    unittest.main()