"""單位轉換小工具（Unit Converter）

版本 1：攝氏溫度轉換為華氏溫度。
"""


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    print("== 攝氏 → 華氏 ==")
    for c in (-40, 0, 37, 100):
        print(f"{c:>8.1f} °C = {celsius_to_fahrenheit(c):>8.1f} °F")
