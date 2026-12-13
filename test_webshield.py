import unittest
from webshield import get_grade, get_grade_color, _error_result, SECURITY_HEADERS
from colorama import Fore


class TestGetGrade(unittest.TestCase):

    def test_all_headers_present_gets_A(self):
        """6 out of 6 headers should return grade A."""
        grade = get_grade(6, 6)
        self.assertEqual(grade, "A")

    def test_no_headers_present_gets_F(self):
        """0 out of 6 headers should return grade F."""
        grade = get_grade(0, 6)
        self.assertEqual(grade, "F")

    def test_half_headers_gets_C(self):
        """3 out of 6 headers should return grade C."""
        grade = get_grade(3, 6)
        self.assertEqual(grade, "C")

    def test_most_headers_gets_B(self):
        """5 out of 6 headers should return grade B."""
        grade = get_grade(5, 6)
        self.assertEqual(grade, "B")

    def test_one_header_gets_F(self):
        """1 out of 6 headers should return grade F."""
        grade = get_grade(1, 6)
        self.assertEqual(grade, "F")


class TestGetGradeColor(unittest.TestCase):

    def test_A_is_green(self):
        self.assertEqual(get_grade_color("A"), Fore.GREEN)

    def test_B_is_cyan(self):
        self.assertEqual(get_grade_color("B"), Fore.CYAN)

    def test_C_is_yellow(self):
        self.assertEqual(get_grade_color("C"), Fore.YELLOW)

    def test_F_is_red(self):
        self.assertEqual(get_grade_color("F"), Fore.RED)


class TestErrorResult(unittest.TestCase):

    def test_error_result_has_correct_url(self):
        """Error result should contain the original URL."""
        result = _error_result("https://example.com", "Connection failed")
        self.assertEqual(result["url"], "https://example.com")

    def test_error_result_grade_is_F(self):
        """Error result should always be graded F."""
        result = _error_result("https://example.com", "Connection failed")
        self.assertEqual(result["grade"], "F")

    def test_error_result_headers_are_ERROR(self):
        """All headers in an error result should say ERROR."""
        result = _error_result("https://example.com", "Connection failed")
        for header in SECURITY_HEADERS:
            self.assertEqual(result[header], "ERROR")

    def test_error_result_headers_present_is_zero(self):
        """Error result should show 0 headers present."""
        result = _error_result("https://example.com", "Connection failed")
        self.assertEqual(result["headers_present"], 0)


if __name__ == "__main__":
    unittest.main()
