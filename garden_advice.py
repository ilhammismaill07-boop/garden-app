"""Provide gardening advice based on the season and plant type."""


def get_season_advice(season):
    """Return gardening advice for the selected season."""
    if season == "summer":
        return "Water your plants regularly and provide some shade."
    elif season == "winter":
        return "Protect your plants from frost with covers."
    else:
        return "No advice for this season."


def get_plant_advice(plant_type):
    """Return gardening advice for the selected plant type."""
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    elif plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        return "No advice for this type of plant."


def main():
    """Get user input and display the relevant gardening advice."""
    # Remove extra spaces and convert input to lowercase.
    season = input("Enter the season (summer/winter): ").strip().lower()
    plant_type = input(
        "Enter the plant type (flower/vegetable): "
    ).strip().lower()

    # Display advice based on the user's choices.
    print(get_season_advice(season))
    print(get_plant_advice(plant_type))


if __name__ == "__main__":
    main()
