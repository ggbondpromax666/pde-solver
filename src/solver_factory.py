from .grid import Grid
from .boundary import BoundaryCondition
from .pde_solver import PDESolver
from .heat_solver import HeatSolver
from .wave_solver import WaveSolver
from .poisson_solver import PoissonSolver


class SolverFactory:
    """工厂模式：根据方程类型创建对应求解器实例。"""

    _solver_registry = {
        "heat": HeatSolver,
        "wave": WaveSolver,
        "poisson": PoissonSolver,
    }

    @staticmethod
    def register(eq_type: str, solver_cls):
        SolverFactory._solver_registry[eq_type] = solver_cls

    @staticmethod
    def create_solver(eq_type: str, grid: Grid,
                      bc: BoundaryCondition = None, **params) -> PDESolver:
        eq_type_lower = eq_type.lower()
        if eq_type_lower not in SolverFactory._solver_registry:
            raise ValueError(
                f"不支持的方程类型: '{eq_type}'。"
                f"支持的类型: {list(SolverFactory._solver_registry.keys())}")
        solver_cls = SolverFactory._solver_registry[eq_type_lower]
        return solver_cls(grid, bc, **params)

    @staticmethod
    def list_supported() -> list:
        return list(SolverFactory._solver_registry.keys())
