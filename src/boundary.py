from abc import ABC, abstractmethod
import numpy as np


class BoundaryCondition(ABC):
    """边界条件抽象基类。"""

    def __init__(self, bc_type: str = "abstract"):
        self.bc_type = bc_type

    @abstractmethod
    def apply(self, u: np.ndarray, grid) -> None:
        pass

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(type={self.bc_type})"


class DirichletBC(BoundaryCondition):
    """第一类边界条件：边界上固定函数值。"""

    def __init__(self, left_value: float = 0.0, right_value: float = 0.0,
                 top_value: float = 0.0, bottom_value: float = 0.0):
        super().__init__(bc_type="Dirichlet")
        self.left_value = left_value
        self.right_value = right_value
        self.top_value = top_value
        self.bottom_value = bottom_value

    def apply(self, u: np.ndarray, grid) -> None:
        if u.ndim == 1:
            u[0] = self.left_value
            u[-1] = self.right_value
        elif u.ndim == 2:
            u[0, :] = self.bottom_value
            u[-1, :] = self.top_value
            u[:, 0] = self.left_value
            u[:, -1] = self.right_value


class NeumannBC(BoundaryCondition):
    """第二类边界条件：边界上固定导数值（一阶差分近似）。"""

    def __init__(self, left_deriv: float = 0.0, right_deriv: float = 0.0):
        super().__init__(bc_type="Neumann")
        self.left_deriv = left_deriv
        self.right_deriv = right_deriv

    def apply(self, u: np.ndarray, grid) -> None:
        dx = grid.dx
        u[0] = u[1] - dx * self.left_deriv
        u[-1] = u[-2] + dx * self.right_deriv
