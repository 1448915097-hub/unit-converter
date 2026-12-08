"""converter.py 的單元測試（Commit 6 新增，用於驗證後續修改是否破壞既有功能）。"""

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from converter import (
    celsius_to_fahrenheit,
    convert,
    fahrenheit_to_celsius,
    km_to_miles,
    main,
    miles_to_km,
)


class TemperatureTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32)
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212)
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0)
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100)
        self.assertAlmostEqual(fahrenheit_to_celsius(98.6), 37)

    def test_temperature_round_trip(self):
        for c in (-273.15, -10, 0, 25.5, 1000):
            self.assertAlmostEqual(fahrenheit_to_celsius(celsius_to_fahrenheit(c)), c)

    def test_below_absolute_zero(self):
        with self.assertRaises(ValueError):
            celsius_to_fahrenheit(-300)
        with self.assertRaises(ValueError):
            fahrenheit_to_celsius(-500)


class LengthTests(unittest.TestCase):
    def test_length_conversion(self):
        self.assertAlmostEqual(miles_to_km(1), 1.609344)
        self.assertAlmostEqual(km_to_miles(1.609344), 1)

    def test_invalid_distance(self):
        with self.assertRaises(ValueError):
            km_to_miles(-5)
        with self.assertRaises(TypeError):
            km_to_miles("10")
        with self.assertRaises(TypeError):
            miles_to_km(True)


class InterfaceTests(unittest.TestCase):
    def test_convert_output(self):
        self.assertEqual(convert("c2f", 100), "100 °C = 212.00 °F")
        with self.assertRaises(ValueError):
            convert("abc", 1)

    def test_cli_rejects_bad_input(self):
        # 隱藏命令列輸出，只檢查回傳碼
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(main(["c2f", "abc"]), 1)
            self.assertEqual(main(["km2mi", "-3"]), 1)
            self.assertEqual(main(["c2f", "25"]), 0)


if __name__ == "__main__":
    unittest.main()
