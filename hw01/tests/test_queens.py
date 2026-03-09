import pytest
from src.queens import solve_n_queens

def test_n_queens_4_solutions():
    """验证4皇后问题有2个解"""
    solutions = solve_n_queens(4)
    assert len(solutions) == 2, f"预期2个解，实际得到{len(solutions)}个"

def test_n_queens_8_solutions():
    """验证8皇后问题有92个解"""
    solutions = solve_n_queens(8)
    assert len(solutions) == 92, f"预期92个解，实际得到{len(solutions)}个"

if __name__ == "__main__":
    pytest.main(["-v"])