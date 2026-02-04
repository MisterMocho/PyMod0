def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    """
    Function that takes 3 parameters, and formats what it prints
    according to the unit type received.
    """
    unit_list: list[str] = ["packets", "grams", "area"]
    syntax: str = ("available" if unit == unit_list[0] else
                   "total" if unit == unit_list[1] else
                   "square meters" if unit == unit_list[2] else
                   "Unknown unit type")
    seed: str = seed_type.capitalize()
    if unit not in unit_list:
        print(f"{syntax}")
    else:
        print(f"{seed} seeds: {quantity} {unit} {syntax}")


if __name__ == "__main__":
    ft_seed_inventory("tomato", 15, "packets")
    ft_seed_inventory("carrot", 8, "grams")
    ft_seed_inventory("Lettuce", 12, "area")
    ft_seed_inventory("Lemon", 2, "regatteon")
