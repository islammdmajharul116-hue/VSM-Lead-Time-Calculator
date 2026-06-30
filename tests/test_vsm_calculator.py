import unittest

from src.vsm_calculator import calculate_vsm_metrics, format_percent


class TestVSMCalculator(unittest.TestCase):
    def test_calculates_vsm_metrics(self):
        result = calculate_vsm_metrics(
            cycle_time=30,
            changeover_time=10,
            uptime_percent=80,
        )

        self.assertEqual(result.process_time, 40)
        self.assertEqual(result.total_lead_time, 50)
        self.assertEqual(result.value_add_ratio, 0.6)
        self.assertEqual(result.non_value_add_ratio, 0.4)

    def test_rejects_invalid_uptime(self):
        with self.assertRaises(ValueError):
            calculate_vsm_metrics(30, 10, 0)

        with self.assertRaises(ValueError):
            calculate_vsm_metrics(30, 10, 120)

    def test_rejects_negative_times(self):
        with self.assertRaises(ValueError):
            calculate_vsm_metrics(-1, 10, 90)

        with self.assertRaises(ValueError):
            calculate_vsm_metrics(30, -1, 90)

    def test_formats_percent(self):
        self.assertEqual(format_percent(0.625), "62.50%")


if __name__ == "__main__":
    unittest.main()
