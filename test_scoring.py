from scoring import min_max_score

def test_lowest_value_scores_zero():
    assert min_max_score(-11.8, -11.8, 26.9) == 0

def test_highest_value_scores_hundred():
    assert min_max_score(26.9, -11.8, 26.9) == 100

def test_middle_value_lake_nona():
    assert round(min_max_score(-8.6, -11.8, 26.9), 1) == 8.3