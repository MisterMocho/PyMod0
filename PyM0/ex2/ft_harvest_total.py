def ft_harvest_total() -> None:
    """Sums total amount of harvest during 3 days"""
    day_1: int = int(input("Day 1 harvest: "))
    day_2: int = int(input("Day 2 harvest: "))
    day_3: int = int(input("Day 3 harvest: "))
    total: int = day_1 + day_2 + day_3
    print(f"Total harvest: {total}")


if __name__ == "__main__":
    ft_harvest_total()
