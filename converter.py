"""單位轉換小工具（Unit Converter）

版本 6：統一輸入驗證、溫度不得低於絕對零度、命令列介面與例外處理。

使用方式：
    python converter.py              # 顯示示範轉換表
    python converter.py c2f 100      # 攝氏 → 華氏
    python converter.py f2c 98.6     # 華氏 → 攝氏
    python converter.py km2mi 42.195 # 公里 → 英里
    python converter.py mi2km 26.2   # 英里 → 公里
"""

import math
import sys

KM_PER_MILE = 1.609344     # 國際英里定義：1 mile = 1.609344 km
ABSOLUTE_ZERO_C = -273.15  # 絕對零度（攝氏）
ABSOLUTE_ZERO_F = -459.67  # 絕對零度（華氏）


def _require_number(value):
    """所有轉換共用的檢查：必須是有限數值（布林值不算數值）。"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"輸入必須是數值，收到：{value!r}")
    if not math.isfinite(value):
        raise ValueError("輸入必須是有限數值")


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    _require_number(celsius)
    if celsius < ABSOLUTE_ZERO_C:
        raise ValueError(f"溫度不可低於絕對零度 {ABSOLUTE_ZERO_C} °C")
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """華氏轉攝氏：C = (F − 32) × 5/9"""
    _require_number(fahrenheit)
    if fahrenheit < ABSOLUTE_ZERO_F:
        raise ValueError(f"溫度不可低於絕對零度 {ABSOLUTE_ZERO_F} °F")
    return (fahrenheit - 32) * 9 / 5


def _validate_distance(value):
    """距離必須是有限且非負的數值。"""
    _require_number(value)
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


# 模式名稱 → (轉換函式, 來源單位, 目標單位)
CONVERSIONS = {
    "c2f": (celsius_to_fahrenheit, "°C", "°F"),
    "f2c": (fahrenheit_to_celsius, "°F", "°C"),
    "km2mi": (km_to_miles, "km", "mi"),
    "mi2km": (miles_to_km, "mi", "km"),
}


def convert(mode, value):
    """依模式名稱執行轉換，回傳格式化後的結果字串。"""
    if mode not in CONVERSIONS:
        raise ValueError(f"不支援的模式：{mode}（可用：{', '.join(CONVERSIONS)}）")
    func, src, dst = CONVERSIONS[mode]
    return f"{value:g} {src} = {func(value):.2f} {dst}"


def demo():
    """印出各模式的示範轉換表。"""
    samples = {
        "c2f": (-40, 0, 37, 100),
        "f2c": (-40, 32, 98.6, 212),
        "km2mi": (1, 5, 10, 42.195),
        "mi2km": (1, 3.1, 26.2),
    }
    for mode, values in samples.items():
        print(f"== {mode} ==")
        for v in values:
            print("  " + convert(mode, v))


def main(argv=None):
    """命令列進入點；成功回傳 0，輸入錯誤回傳 1。"""
    args = sys.argv[1:] if argv is None else argv
    if not args:
        demo()
        return 0
    if len(args) != 2:
        print("用法：python converter.py <模式> <數值>，模式：" + ", ".join(CONVERSIONS),
              file=sys.stderr)
        return 1
    mode, raw = args
    try:
        value = float(raw)
    except ValueError:
        print(f"錯誤：「{raw}」不是有效的數值", file=sys.stderr)
        return 1
    try:
        print(convert(mode, value))
    except (TypeError, ValueError) as err:
        print(f"錯誤：{err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
