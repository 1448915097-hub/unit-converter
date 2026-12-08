"""單位轉換小工具（Unit Converter）

版本 4（feature/new-function）：長度轉換加入輸入驗證。
"""

import math

KM_PER_MILE = 1.609344  # 國際英里定義：1 mile = 1.609344 km


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """華氏轉攝氏：C = (F − 32) × 5/9"""
    return (fahrenheit - 32) * 5 / 9


def _validate_distance(value):
    """距離必須是有限且非負的數值（布林值不算數值）。"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"距離必須是數值，收到：{value!r}")
    if not math.isfinite(value):
        raise ValueError("距離必須是有限數值")
    if value < 0:
        raise ValueError(f"距離不可為負數，收到：{value}")


def km_to_miles(km):
    """公里轉英里"""
    _validate_distance(km)
    return km / KM_PER_MILE


def miles_to_km(miles):
    """英里轉公里"""
    _validate_distance(miles)
    return miles * KM_PER_MILE


if __name__ == "__main__":
    print("== 攝氏 → 華氏 ==")
    for c in (-40, 0, 37, 100):
        print(f"{c:>8.1f} °C = {celsius_to_fahrenheit(c):>8.1f} °F")

    print("== 華氏 → 攝氏 ==")
    for f in (-40, 32, 98.6, 212):
        print(f"{f:>8.1f} °F = {fahrenheit_to_celsius(f):>8.1f} °C")

    print("== 公里 → 英里 ==")
    for km in (1, 5, 10, 42.195):
        print(f"{km:>8.3f} km = {km_to_miles(km):>8.3f} mi")

    print("== 輸入驗證 ==")
    for bad in (-5, "10"):
        try:
            km_to_miles(bad)
        except (TypeError, ValueError) as err:
            print(f"已攔截錯誤輸入 {bad!r}：{err}")
