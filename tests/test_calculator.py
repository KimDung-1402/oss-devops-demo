import unittest
from src.calculator import calculate_average, load_env_config, export_summary

class TestCalculator(unittest.TestCase):
    def test_environment_config(self):
        cfg = load_env_config("staging")
        self.assertEqual(cfg["port"], 8081)
        self.assertTrue(cfg["strictValidation"])

    def test_average_normal(self):
        self.assertEqual(calculate_average([8.0, 9.0, 10.0]), 9.0)

    def test_export_summary(self):
        res = export_summary("Duc", [8.5, 9.5])
        self.assertEqual(res["average"], 9.0)

if __name__ == "__main__":
    unittest.main()

class TestRegressionEmptyInput(unittest.TestCase):
    def test_average_empty_list(self):
        self.assertEqual(calculate_average([]), 0.0)