import numpy as np
import matplotlib.pyplot as plt
from .grid import Grid
from .boundary import BoundaryCondition
from .pde_solver import PDESolver


class WaveSolver(PDESolver):
    """一维波动方程 u_tt = c^2 * u_xx，中心差分格式。"""

    def __init__(self, grid: Grid, bc: BoundaryCondition = None,
                 c: float = 1.0):
        super().__init__(grid, bc, c=c)
        self.c = c

    def solve(self) -> np.ndarray:
        nx, nt = self.grid.nx, self.grid.nt
        dx, dt = self.grid.dx, self.grid.dt
        c = self.c
        cfl = c * dt / dx
        if cfl > 1.0:
            print(f"[警告] CFL数 = {cfl:.4f} > 1.0")

        r2 = cfl ** 2
        self.solution = np.zeros((nt, nx))

        if hasattr(self, '_u0_func'):
            self.solution[0, :] = self._u0_func(self.grid.x)

        if nt > 1:
            u0 = self.solution[0, :]
            u1 = self.solution[1, :]
            u1[1:-1] = u0[1:-1] + 0.5 * r2 * (u0[2:] - 2 * u0[1:-1] + u0[:-2])
            if self.bc is not None:
                self.bc.apply(u1, self.grid)

        for n in range(1, nt - 1):
            u_prev = self.solution[n - 1, :]
            u_curr = self.solution[n, :]
            u_next = self.solution[n + 1, :]
            u_next[1:-1] = (2 * u_curr[1:-1] - u_prev[1:-1]
                            + r2 * (u_curr[2:] - 2 * u_curr[1:-1] + u_curr[:-2]))
            if self.bc is not None:
                self.bc.apply(u_next, self.grid)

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
        axes[0].set_title("Wave Equation - String Displacement")
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)

        c = axes[1].contourf(grid.x, grid.t, sol, levels=50, cmap="RdBu_r")
        plt.colorbar(c, ax=axes[1], label="Displacement u")
        axes[1].set_xlabel("x")
        axes[1].set_ylabel("t")
        axes[1].set_title("Wave Equation - Space-Time")

        plt.tight_layout()
        if save_path:
            fig.savefig(save_path, dpi=150, bbox_inches="tight")
            print(f"[WaveSolver] 图像已保存至: {save_path}")
        else:
            plt.show()
        plt.close(fig)
