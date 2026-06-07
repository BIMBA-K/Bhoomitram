soil_data = {
    "sandy": {"N":20,"P":20,"K":20,"ph":6.0},
    "loamy": {"N":50,"P":40,"K":40,"ph":6.5},
    "clay": {"N":60,"P":50,"K":50,"ph":7.0},
    "black": {"N":70,"P":45,"K":60,"ph":7.2},
    "red": {"N":40,"P":30,"K":35,"ph":6.8}
}

def get_soil_features(soil_type):
    soil_type = soil_type.lower()
    return soil_data.get(soil_type, soil_data["loamy"])