"""單位轉換小工具（Unit Converter）

版本 2：攝氏 ↔ 華氏 雙向溫度轉換。
"""


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """華氏轉攝氏：C = (F − 32) × 5/9"""
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    print("== 攝氏 → 華氏 ==")
    for c in (-40, 0, 37, 100):
        print(f"{c:>8.1f} °C = {celsius_to_fahrenheit(c):>8.1f} °F")

    print("== 華氏 → 攝氏 ==")
    for f in (-40, 32, 98.6, 212):
        print(f"{f:>8.1f} °F = {fahrenheit_to_celsius(f):>8.1f} °C")
