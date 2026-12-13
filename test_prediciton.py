"""
Module: test_prediction.py
Author: Michael Lugo
Course: AAI-551 WS
Description: Tests the water main break prediction system.
"""

import pytest
from predictor import calculate_break_risk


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