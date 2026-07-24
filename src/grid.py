import numpy as np


class Grid:
    """空间/时间离散化网格，支持一维和二维。"""

    def __init__(self, x_start: float, x_end: float, nx: int,
                 t_start: float = 0.0, t_end: float = 1.0, nt: int = 100,
                 y_start: float = None, y_end: float = None, ny: int = None):
        self.x_start = x_start
        self.x_end = x_end
        self.nx = nx
        self.dx = (x_end - x_start) / (nx - 1)
        self.x = np.linspace(x_start, x_end, nx)

        self.t_start = t_start
        self.t_end = t_end
        self.nt = nt
        self.dt = (t_end - t_start) / (nt - 1) if nt > 1 else 0.0
        self.t = np.linspace(t_start, t_end, nt)

        self.is_2d = (y_start is not None and y_end is not None and ny is not None)
        if self.is_2d:
            self.y_start = y_start
            self.y_end = y_end
            self.ny = ny
            self.dy = (y_end - y_start) / (ny - 1)
            self.y = np.linspace(y_start, y_end, ny)
        else:
            self.y_start = self.y_end = self.ny = self.dy = self.y = None

    def get_meshgrid(self):
        if not self.is_2d:
            raise ValueError("当前网格不是二维网格，无法生成 meshgrid。")
        return np.meshgrid(self.x, self.y)

    def info(self) -> str:
        base = (f"Grid: x=[{self.x_start}, {self.x_end}], nx={self.nx}, "
                f"dx={self.dx:.4f}\n"
                f"      t=[{self.t_start}, {self.t_end}], nt={self.nt}, "
                f"dt={self.dt:.6f}")
        if self.is_2d:
            base += (f"\n      y=[{self.y_start}, {self.y_end}], "
                     f"ny={self.ny}, dy={self.dy:.4f}")
        return base
