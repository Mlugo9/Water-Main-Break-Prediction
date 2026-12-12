"""
Module: predictor.py
Team: Jeffrey Ober, Andy Lian, Michael Lugo
Author: Andy Lian
Date: 12/11/2026
Course: AAI-551 WS
Description: Calculates water main break risk and lifespan predictions
"""

import numpy as np
import pandas as pd
from models import Pipe, Pipe_Network


def calculate_break_risk(breakage, years, base=0.075):
    """Finds break risk percent"""
    #edge case if numbers are negative
    if breakage < 0 or years <= 0:
        raise ValueError("Invalid")

    # Exponential hazard formula in percent *100
    hazard = base + (breakage / years) * 0.25
    probability = float(1.0 - np.exp(-hazard)) * 100

    final= round(probability, 2)
    return final


def save_to_dict(pipes):
    """Saves all pipes into one dictionary"""
    data = {}
    #store each pipe by its id for quick lookup for accessibility 
    for pipe in pipes:
        data[pipe.pipe_id] = {
            "location": pipe.location,
            "breaks": pipe.count_breaks(),
            "dates": pipe.dates,
        }
    return data

