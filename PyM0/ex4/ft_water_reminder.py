def ft_water_reminder() -> None:
    """Reminds us to water the plants if more than 2 days passed"""
    if int(input("Days since last watering: ")) > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")


if __name__ == "__main__":
    ft_water_reminder()
