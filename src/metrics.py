def calculate_per_90(value, minutes):
    '''Normalizes a metric to its per-90-minutes equivalent.'''
    if minutes <= 0:
        return 0.0
    return (value / minutes) * 90


def classify_shot_xg(xg, penalty, threshold=0.30):
    '''Classifies a shot as penalty, high, or low quality based on xG.'''
    if penalty:
        return "penalty"
    if xg >= threshold:
        return "high"
    return "low"