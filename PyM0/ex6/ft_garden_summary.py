def ft_garden_summary() -> None:
    """Small function that takes and shows Garden name and plant number"""
    garden_name = input("Enter garden name: ")
    plant_number = input("Enter number of plants: ")
    print(
        f"Garden: {garden_name}\n"
        f"Plants: {plant_number}\n"
        "Status: Growing well!"
    )


if __name__ == "__main__":
    ft_garden_summary()
