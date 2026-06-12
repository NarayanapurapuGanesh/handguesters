# utils.py
import math

def calculate_distance(p1, p2):
    """Euclidean distance between two (x,y) points/tuples."""
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def clamp(val, min_val, max_val):
    """Constrain value between min and max."""
    return max(min_val, min(val, max_val))

def map_range(value, in_min, in_max, out_min, out_max):
    """Linear mapping."""
    if (in_max - in_min) == 0: return out_min
    return (value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min
