from razzo.units import bar_to_pascal


def test_one_bar():
    assert bar_to_pascal(1) == 100000
    
def test_five_bar():
    assert bar_to_pascal(5) == 500000
    
def test_twohalf_bar():
    assert bar_to_pascal(2.5) == 250000