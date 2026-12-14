"""
Module: test_prediction.py
Team: Jeffrey Ober, Andy Lian, Michael Lugo
Author: Michael Lugo
Date: 12/14/2026
Course: AAI-551 WS
Description: Tests the water main break prediction system.
"""

import pytest
from predictor import calculate_break_risk
from predictor import Broken
from models import Pipe_Network
from datetime import datetime
from models import Pipe
from data_handler import date

def test_valid_risk():
    """Tests the risk calculation with valid inputs"""
    assert calculate_break_risk(3, 5) == pytest.approx(20.15)

def test_negative_breaks():
    """Tests if negative breaks raise an error"""
    with pytest.raises(ValueError):
        calculate_break_risk(-1, 5)

def test_invalid_years():
    """Tests if zero years raises an error"""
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

def test_duplicate_pipe():
    """Tests if duplicate pipes are prevented"""
    network = Pipe_Network("NYC")
    network.add_pipe(Pipe("1", "Broadway"))
    network.add_pipe(Pipe("1", "Broadway"))
    assert len(network.pipes) == 1

def test_break_count():
    """Tests if historical pipe breaks are counted corectly"""
    pipe = Pipe("1", "Broadway")
    pipe.add_date(datetime(2024, 1, 1))
    pipe.add_date(datetime(2025, 1, 1))
    assert pipe.count_breaks() == 2

def test_invalid_date():
    """Tests if invalid dates are handled correctly"""
    assert date("Invalid Date") is None