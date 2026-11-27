from scoring import min_max_score
from scoring import min_max_score, temperature_label

def test_lowest_value_scores_zero():
    assert min_max_score(-11.8, -11.8, 26.9) == 0

def test_highest_value_scores_hundred():
    assert min_max_score(26.9, -11.8, 26.9) == 100

def test_middle_value_lake_nona():
    assert round(min_max_score(-8.6, -11.8, 26.9), 1) == 8.3

def test_temperature_labels_at_cutoffs():
    assert temperature_label(75) == "Hot"
    assert temperature_label(74.9) == "Warm"
    assert temperature_label(50) == "Warm"
    assert temperature_label(25) == "Cool"
    assert temperature_label(24.9) == "Cold"