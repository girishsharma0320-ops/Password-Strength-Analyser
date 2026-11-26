import unittest

from analyser.strength_checker import analyse_password
from analyser.password_patterns import detect_patterns


class PasswordStrengthTests(unittest.TestCase):

    def test_common_password_is_weak(self):
        result = analyse_password("123456")
        self.assertEqual(result["strength"], "Weak")
        self.assertEqual(result["score"], 0)

    def test_password123_is_weak(self):
        result = analyse_password("password123")
        self.assertEqual(result["strength"], "Weak")

    def test_repeated_characters_are_detected(self):
        patterns = detect_patterns("aaaaaa")
        self.assertTrue(
            any("Repeated characters" in item for item in patterns)
        )

    def test_number_sequence_is_detected(self):
        patterns = detect_patterns("12345678")
        self.assertTrue(
            any("sequence" in item for item in patterns)
        )

    def test_keyboard_pattern_is_detected(self):
        patterns = detect_patterns("qwerty123")
        self.assertTrue(
            any("keyboard pattern" in item for item in patterns)
        )

    def test_longer_password_receives_length_points(self):
        short_result = analyse_password("abc")
        long_result = analyse_password("RiverStoneCloud")

        self.assertGreater(
            long_result["score"],
            short_result["score"]
        )

    def test_empty_password_is_weak(self):
        result = analyse_password("")
        self.assertEqual(result["strength"], "Weak")
        self.assertEqual(result["score"], 0)


if __name__ == "__main__":
    unittest.main()
