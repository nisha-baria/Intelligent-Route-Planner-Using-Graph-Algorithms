def calculate_dynamic_traffic_multiplier(congestion_level):
    """
    Simulates dynamic real-time grid traffic updates parameters scaling factors.
    Values range from 1.0 (Clear) to 2.5 (Severe Jam).
    """
    traffic_matrix = {
        "clear": 1.0,
        "moderate": 1.4,
        "heavy": 1.9,
        "gridlock": 2.5
    }
    return traffic_matrix.get(congestion_level.lower(), 1.0)