import unittest
from src.calculator import calculate_average, load_env_config

class TestCalculator(unittest.TestCase):
    def test_environment_config(self):
        cfg = load_env_config("staging")
        self.assertEqual(cfg["port"], 8081)
        self.assertTrue(cfg["strictValidation"])

    def test_average_normal(self):
        self.assertEqual(calculate_average([8.0, 9.0, 10.0]), 9.0)

if __name__ == "__main__":
    unittest.main()
