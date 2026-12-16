from hello_world.class_file import Calculate


def test_calculator():
    ins = Calculate()
    assert ins.addition(3, 5) == 8
    assert ins.minus(10, 3) == 7
    assert ins.divide(100, 5) == 20
    assert ins.percentage(100, 5) == "5.0%"
