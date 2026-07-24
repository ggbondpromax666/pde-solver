from abc import ABC, abstractmethod
import numpy as np
from .grid import Grid
from .boundary import BoundaryCondition


class PDESolver(ABC):
    """偏微分方程求解器抽象基类（模板方法模式）。"""

    def __init__(self, grid: Grid, bc: BoundaryCondition = None, **params):
        self.grid = grid
        self.bc = bc
        self.params = params
        self.solution = None

    @abstractmethod
    def solve(self) -> np.ndarray:
        pass

    def set_initial_condition(self, u0_func):
        self._u0_func = u0_func

    def set_boundary_condition(self, bc: BoundaryCondition) -> None:
        self.bc = bc

    def get_solution(self) -> np.ndarray:
        if self.solution is None:
            raise RuntimeError("尚未执行求解，请先调用 solve() 方法。")
        return self.solution

    def visualize(self, save_path: str = None):
        """可视化求解结果。子类可重写。"""
        if self.solution is None:
            raise RuntimeError("尚未执行求解，请先调用 solve() 方法。")

    def info(self) -> str:
        return (f"{self.__class__.__name__}\n"
                f"  {self.grid.info()}\n"
                f"  边界条件: {self.bc}\n"
                f"  参数: {self.params}")
