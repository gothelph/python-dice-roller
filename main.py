"""Бросить один или несколько кубиков с заданным числом граней."""

import argparse
import random
import re

EXPRESSION = re.compile(r"(\d+)d(\d+)([+-]\d+)?", flags=re.ASCII | re.IGNORECASE)


def dice_spec(value: str) -> tuple[int, int, int]:
    match = EXPRESSION.fullmatch(value)
    if not match:
        raise argparse.ArgumentTypeError("используйте формат 2d6 или 2d6+3")
    count_text, sides_text, modifier_text = match.groups()
    try:
        count, sides = int(count_text), int(sides_text)
        modifier = int(modifier_text or "0")
    except ValueError as exc:
        raise argparse.ArgumentTypeError("слишком длинное число") from exc
    if not 1 <= count <= 100 or not 2 <= sides <= 1000:
        raise argparse.ArgumentTypeError("число кубиков от 1 до 100, число граней от 2 до 1000")
    return count, sides, modifier


def main() -> None:
    parser = argparse.ArgumentParser(description="Броски кубиков для настольных игр")
    parser.add_argument("expression", type=dice_spec, help="например, 2d6+3")
    args = parser.parse_args()
    count, sides, modifier = args.expression
    rolls = [random.randint(1, sides) for _ in range(count)]
    print("Кубики:", ", ".join(map(str, rolls)))
    if modifier:
        print(f"Поправка: {modifier:+d}")
    print(f"Итого: {sum(rolls) + modifier}")


if __name__ == "__main__":
    main()
