import numpy as np
import matplotlib.pyplot as plt
from .grid import Grid
from .boundary import BoundaryCondition
from .pde_solver import PDESolver


class PoissonSolver(PDESolver):
    """二维泊松方程 u_xx + u_yy = f(x,y)，Jacobi/Gauss-Seidel 迭代。"""

    def __init__(self, grid: Grid, bc: BoundaryCondition = None,
                 f_source=None, max_iter: int = 5000, tol: float = 1e-5,
                 method: str = "gauss_seidel"):
        super().__init__(grid, bc, f_source=f_source, max_iter=max_iter,
                         tol=tol, method=method)
        if not grid.is_2d:
            raise ValueError("PoissonSolver 需要二维网格。")
        self.f_source = f_source if f_source is not None else lambda x, y: 0.0
        self.max_iter = max_iter
        self.tol = tol
        self.method = method

    def solve(self) -> np.ndarray:
        nx, ny = self.grid.nx, self.grid.ny
        dx, dy = self.grid.dx, self.grid.dy
        X, Y = self.grid.get_meshgrid()
        F = self.f_source(X, Y)

        u = np.zeros((ny, nx))
        if hasattr(self, '_u0_func'):
            u = self._u0_func(X, Y)

        if self.bc is not None:
            self.bc.apply(u, self.grid)

        dx2, dy2 = dx * dx, dy * dy
        denom = 2.0 * (dx2 + dy2)

        for iteration in range(self.max_iter):
            u_old = u.copy()

            if self.method == "jacobi":
                u_new = u.copy()
                for i in range(1, ny - 1):
                    for j in range(1, nx - 1):
                        u_new[i, j] = (
                            dy2 * (u[i + 1, j] + u[i - 1, j])
                            + dx2 * (u[i, j + 1] + u[i, j - 1])
                            - dx2 * dy2 * F[i, j]
                        ) / denom
                u = u_new
            elif self.method == "gauss_seidel":
                for i in range(1, ny - 1):
                    for j in range(1, nx - 1):
                        u[i, j] = (
                            dy2 * (u[i + 1, j] + u[i - 1, j])
                            + dx2 * (u[i, j + 1] + u[i, j - 1])
                            - dx2 * dy2 * F[i, j]
                        ) / denom

            if self.bc is not None:
                self.bc.apply(u, self.grid)

            diff = np.max(np.abs(u - u_old))
            if diff < self.tol:
                print(f"[PoissonSolver] {self.method} 收敛，"
                      f"迭代 {iteration + 1} 次，误差 {diff:.2e}")
                break
        else:
            print(f"[PoissonSolver] 达最大迭代次数 {self.max_iter}，"
                  f"误差 {diff:.2e}")

        self.solution = u
        return self.solution

    def visualize(self, exact_solution: np.ndarray = None, save_path: str = None):
        super().visualize()
        X, Y = self.grid.get_meshgrid()
        sol = self.solution

        if exact_solution is not None:
            fig, axes = plt.subplots(1, 3, figsize=(14, 4))
            im = axes[0].contourf(X, Y, sol, levels=30, cmap="viridis")
            plt.colorbar(im, ax=axes[0], label="u")
            axes[0].set_xlabel("x"); axes[0].set_ylabel("y")
            axes[0].set_title("Poisson Equation - Numerical")

            im2 = axes[1].contourf(X, Y, exact_solution, levels=30, cmap="viridis")
            plt.colorbar(im2, ax=axes[1], label="u")
            axes[1].set_xlabel("x"); axes[1].set_ylabel("y")
            axes[1].set_title("Poisson Equation - Analytical")

            error = np.abs(sol - exact_solution)
            im3 = axes[2].contourf(X, Y, error, levels=30, cmap="inferno")
            plt.colorbar(im3, ax=axes[2], label="|Error|")
            axes[2].set_xlabel("x"); axes[2].set_ylabel("y")
            axes[2].set_title(f"Error (max={np.max(error):.2e})")
        else:
            fig, ax = plt.subplots(1, 1, figsize=(6, 5))
            im = ax.contourf(X, Y, sol, levels=30, cmap="viridis")
            plt.colorbar(im, ax=ax, label="u")
            ax.set_xlabel("x"); ax.set_ylabel("y")
            ax.set_title("Poisson Equation - Numerical")

        plt.tight_layout()
        if save_path:
            fig.savefig(save_path, dpi=150, bbox_inches="tight")
            print(f"[PoissonSolver] 图像已保存至: {save_path}")
        else:
            plt.show()
        plt.close(fig)
