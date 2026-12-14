
import unittest

from password_checker import (
    calculate_entropy,
    evaluate_password
)


class TestPasswordChecker(unittest.TestCase):

    def test_empty_password_entropy(self):
        self.assertEqual(calculate_entropy(""), 0)

    def test_entropy_increases_with_complexity(self):
        simple = calculate_entropy("aaaaaaaa")
        complex_password = calculate_entropy("Ab12!xYz")

        self.assertGreater(complex_password, simple)

    def test_common_password_is_very_weak(self):
        score, strength, entropy, feedback = (
            evaluate_password("password123")
        )

        self.assertEqual(score, 0)
        self.assertEqual(strength, "Very Weak")

    def test_strong_password(self):
        score, strength, entropy, feedback = (
            evaluate_password("G7!mQ2#vLp9@Xr4$")
        )

        self.assertGreaterEqual(score, 80)
        self.assertEqual(strength, "Very Strong")

    def test_repeated_characters_detected(self):
        score, strength, entropy, feedback = (
            evaluate_password("AAApassword123!")
        )

        self.assertTrue(
            any("repeating" in item.lower()
                for item in feedback)
        )

    def test_short_password_receives_feedback(self):
        score, strength, entropy, feedback = (
            evaluate_password("Ab1!")
        )

        self.assertTrue(
            any("12 characters" in item
                for item in feedback)
        )


if __name__ == "__main__":
    unittest.main()

