from typing import Callable
from decimal import Decimal
import re
from collections.abc import Iterable


def generator_numbers(text: str) -> Iterable[Decimal]:
    pattern = r"\s[\d\.]+\s"
    values = re.findall(pattern, text)
    for m in values:
        yield Decimal(m.strip())


def sum_profit(text: str, func: Callable[[str], Iterable[Decimal]]) -> Decimal:
    total = Decimal("0")
    for m in func(text):
        total += m
    return total


def main():
    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    total_income = sum_profit(text, generator_numbers)
    print(f"Profit: {total_income}")


if __name__ == "__main__":
    main()