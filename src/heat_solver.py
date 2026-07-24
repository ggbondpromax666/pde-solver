import numpy as np
import matplotlib.pyplot as plt
from .grid import Grid
from .boundary import BoundaryCondition
from .pde_solver import PDESolver


class HeatSolver(PDESolver):
    """一维热传导方程 u_t = alpha * u_xx，显式欧拉格式。"""

    def __init__(self, grid: Grid, bc: BoundaryCondition = None,
                 alpha: float = 0.01):
        super().__init__(grid, bc, alpha=alpha)
        self.alpha = alpha

    def solve(self) -> np.ndarray:
        nx, nt = self.grid.nx, self.grid.nt
        dx, dt = self.grid.dx, self.grid.dt
        alpha = self.alpha
        r = alpha * dt / (dx ** 2)
        if r > 0.5:
            print(f"[警告] 稳定性参数 r = {r:.4f} > 0.5")

        self.solution = np.zeros((nt, nx))
        if hasattr(self, '_u0_func'):
            self.solution[0, :] = self._u0_func(self.grid.x)
        else:
            midpoint = (self.grid.x_start + self.grid.x_end) / 2
            self.solution[0, :] = np.exp(-100 * (self.grid.x - midpoint) ** 2)

        for n in range(nt - 1):
            u = self.solution[n, :]
            u_new = self.solution[n + 1, :]
            u_new[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
            if self.bc is not None:
                self.bc.apply(u_new, self.grid)

        return self.solution

    def visualize(self, save_path: str = None):
        super().visualize()
        grid = self.grid
        sol = self.solution

        fig, axes = plt.subplots(1, 2, figsize=(10, 4))

        time_indices = np.linspace(0, grid.nt - 1, min(5, grid.nt), dtype=int)
        for idx in time_indices:
            axes[0].plot(grid.x, sol[idx, :],
                         label=f"t = {grid.t[idx]:.3f}")
        axes[0].set_xlabel("x")
        axes[0].set_ylabel("u(x, t)")
        axes[0].set_title("Heat Equation - Temperature Profile")
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)

        c = axes[1].contourf(grid.x, grid.t, sol, levels=50, cmap="hot")
        plt.colorbar(c, ax=axes[1], label="Temperature u")
        axes[1].set_xlabel("x")
        axes[1].set_ylabel("t")
        axes[1].set_title("Heat Equation - Space-Time Heatmap")

        plt.tight_layout()
        if save_path:
            fig.savefig(save_path, dpi=150, bbox_inches="tight")
            print(f"[HeatSolver] 图像已保存至: {save_path}")
        else:
            plt.show()
        plt.close(fig)
