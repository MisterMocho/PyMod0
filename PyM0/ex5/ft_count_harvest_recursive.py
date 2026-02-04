def print_day(i: int) -> None:
    """Recursively prints days until the 5th"""
    if i <= 5:
        print(f"Day {i}")
        print_day(i + 1)


def ft_count_harvest_recursive() -> None:
    """Passes initial day to the print day function"""
    i = 1
    print_day(i)
    print("Harvest Time!")


if __name__ == "__main__":
    ft_count_harvest_recursive()
