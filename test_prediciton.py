"""
Module: test_prediction.py
Author: Michael Lugo
Course: AAI-551 WS
Description: Tests the water main break prediction system.
"""

import pytest
from predictor import calculate_break_risk
from predictor import Broken
from models import Pipe_Network

def test_valid_risk():
    """Tests the risk calculation with valid inputs"""
    assert calculate_break_risk(3, 5) == pytest.approx(20.15)

def test_negative_breaks():
    """Tests if negative breaks raise an error"""
    with pytest.raises(ValueError):
        calculate_break_risk(-1, 5)

def test_invalid_years():
    """Tests if zero years raises an error """
    with pytest.raises(ValueError):
        calculate_break_risk(3, 0)

def test_invalid_probability():
    """Tests if invalid probabilities raise an error"""
    model = Broken()
    with pytest.raises(ValueError):
        model.lifespan(1.5)
    with pytest.raises(ValueError):
        model.lifespan(-0.5)

def test_empty_network():
    """Tests if an empty pipe network raises an error"""
    model = Broken(Pipe_Network("NYC"))
    with pytest.raises(ValueError):
        model.make_matrix()