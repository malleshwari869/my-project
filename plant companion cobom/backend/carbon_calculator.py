def calculate_carbon(land_size, fertilizer, machinery_hours, irrigation):
    # Simple estimation model
    fert_emission = fertilizer * 0.002  # tons CO₂ per kg
    mach_emission = machinery_hours * 0.01  # tons CO₂ per hour
    water_emission = irrigation * 0.000001  # tons CO₂ per litre

    total = (fert_emission + mach_emission + water_emission) / land_size
    return total
