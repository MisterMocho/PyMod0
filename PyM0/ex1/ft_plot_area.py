def ft_plot_area() -> None:
    """Simple function that calculates an area"""
    length: int = int(input("Enter length: "))
    width: int = int(input("Enter width: "))
    area: int = length * width
    print(f"Plot area: {area}")


if __name__ == "__main__":
    ft_plot_area()
