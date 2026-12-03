
"""Đếm số phương án trả góp cho tính năng "Ví Trả Sau" của MoMo."""

from functools import lru_cache


def count_plans_slow(amount):
    """Bản đệ quy thông thường."""
    if amount < 0:
        return 0
    if amount == 0:
        return 1

    return (
        count_plans_slow(amount - 1)
        + count_plans_slow(amount - 2)
        + count_plans_slow(amount - 3)
    )


@lru_cache(maxsize=None)
def count_plans(amount):
    """Đếm số cách trả hết khoản vay bằng Memoization."""
    if amount < 0:
        return 0
    if amount == 0:
        return 1

    return (
        count_plans(amount - 1)
        + count_plans(amount - 2)
        + count_plans(amount - 3)
    )


def count_plans_limited(amount, max_terms):
    """Số cách trả hết amount trong không quá max_terms kỳ."""
    if amount < 0 or max_terms < 0:
        return 0

    dp = [[0] * (max_terms + 1) for _ in range(amount + 1)]

    dp[0][0] = 1

    for terms in range(1, max_terms + 1):
        for current_amount in range(1, amount + 1):
            for step in (1, 2, 3):
                if current_amount >= step:
                    dp[current_amount][terms] += dp[current_amount - step][terms - 1]

    return sum(dp[amount])


@lru_cache(maxsize=None)
def plan_report(amounts, max_terms):
    """List dòng báo cáo cho từng khoản vay."""
    results = []

    for amount in amounts:
        if amount < 0:
            results.append(f"Khoản vay {amount}: Không hợp lệ")
            continue

        total = count_plans(amount)
        limited = count_plans_limited(amount, max_terms)

        results.append(
            f"Khoản vay {amount}: {total} phương án, "
            f"{limited} phương án không quá {max_terms} kỳ"
        )

    return results


if __name__ == "__main__":
    for line in plan_report([1, 3, 5, 10, 0, -2], 3):
        print(line)

    print(plan_report([4], 0)[0])

    print("Khoản 30 triệu:", count_plans(30), "cách")

    print(
        "Khoản 3.000 triệu có",
        len(str(count_plans(3000))),
        "chữ số"
    )
