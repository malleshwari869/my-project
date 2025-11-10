import json

def get_companion_and_pollinators(crop):
    with open("data/crop_pollinator_data.json", "r") as f:
        crop_data = json.load(f)

    companions = crop_data[crop]["companions"]
    pollinators = crop_data[crop]["pollinators"]

    return companions, pollinators
