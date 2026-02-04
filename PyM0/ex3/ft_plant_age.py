def ft_plant_age() -> None:
    """Checks if plants are ready to harvest: at least 61 days old"""
    plant_age: int = int(input("Enter plant age in days: "))
    if plant_age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")


if __name__ == "__main__":
    ft_plant_age()
