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

class Broken:
    """Predicts pipe break risk and years left"""

    def __init__(self, base=0.075):
        """Sets up pipe registry and tracking lists"""
        self.registry = Pipe_Network("NYC")
        self.base = base
        self.high_risk = []
        self.results = {}

    def make_matrix(self, default_years=5):
        """Builds a NumPy matrix of breaks and years for each pipe"""
        #edge case if no pipes were added
        if not self.registry.pipes:
            raise ValueError("No pipe")

        rows = []
        for pipe in self.registry.pipes:
            breaks = pipe.count_breaks()
            #find year span if there are 2 or more dates
            if len(pipe.dates) >= 2:
                years = max((max(pipe.dates) - min(pipe.dates)).days / 365, 1.0)
            else:
                # edge case if few pipes exist
                years = float(default_years)
            rows.append([float(breaks), years])

        val= np.array(rows, dtype=float)
        return val

    def predict_all(self, cutoff=0.60):
        """Scores all pipes and sorts them into HIGH or LOW risk"""
        matrix = self.make_matrix()

        #calculate risk for every pipe within the greater network
        rates =(matrix[:, 0] / matrix[:, 1]) * 0.25 + self.base
        probs =1.0 - np.exp(-rates)

        #clear all data 
        self.high_risk.clear()
        self.results.clear()
        for pipe, prob in zip(self.registry.pipes, probs):
            risk = round(float(prob), 4)
            years_left = self.lifespan(risk)

            #break into high and low risk buckets
            if risk >= cutoff:
                label = "HIGH"
                self.high_risk.append(pipe.pipe_id)
            elif risk <cutoff and risk >= cutoff/2:
                label = "MODERATE"
            else: 
                label= "LOW"

            #save final results for this pipe
            self.results[pipe.pipe_id] = {
                "location": pipe.location,
                "breaks": pipe.count_breaks(),
                "risk": risk,
                "status": label,
                "years_remaining": years_left,
            }

        return self.results