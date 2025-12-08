from pytest import approx
import pytest

def test_water_column_height():
    for _ in range(3):    
        from water_flow import water_column_height
        assert water_column_height(10, 4) == approx(13)
        assert water_column_height(20, 8) == approx(26)

def test_pressure_gain_from_water_height():
    for _ in range(3):
        from water_flow import pressure_gain_from_water_height
        result = pressure_gain_from_water_height(10)
        assert result == approx(0, abs=0.1)        

def test_pressure_loss_from_pipe():
    for _ in range(7):
        from water_flow import pressure_loss_from_pipe
        result = pressure_loss_from_pipe(0.1, 50, 0.02, 2)
        assert result == approx(-199.64, abs=0.1)    
    
def test_pressure_loss_from_fittings():
    for _ in range(5):
        from water_flow import pressure_loss_from_fittings
        result = pressure_loss_from_fittings(2, 3)
        assert result == approx(-0.24, abs=0.001)  

def test_reynolds_number():
    for _ in range(4):
        from water_flow import reynolds_number
        result = reynolds_number(0.1, 2)
        assert result == approx(0, abs=0.1)

def test_pressure_loss_from_pipe_reduction():
    for _ in range(3):
        from water_flow import pressure_loss_from_pipe_reduction
        result = pressure_loss_from_pipe_reduction(0.1, 2, 5000, 0.05)
        assert result == approx(-3.73, abs=0.1)                      

# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])