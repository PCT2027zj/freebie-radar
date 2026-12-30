from freebie_radar import grade
def test_s_grade():
    assert grade("Free API credits, no credit card required") == "S"
def test_a_grade():
    assert grade("New free tier for developers") == "A"
def test_b_grade():
    assert grade("Pricing update") == "B"
