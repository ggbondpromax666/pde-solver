"""偏微分方程数值求解系统 - 入口程序"""
import numpy as np
from src import Grid, DirichletBC, SolverFactory


def main():
    print("=" * 60)
    print("  偏微分方程数值求解系统 (PDE Solver)")
    print("  基于面向对象架构 + 有限差分法 + 工厂模式")
    print("=" * 60)
    print(f"  支持类型: {SolverFactory.list_supported()}")
    print()

    # 一维热传导方程
    print("【演示1】一维热传导方程")
    grid = Grid(x_start=0.0, x_end=1.0, nx=101, t_start=0.0, t_end=0.5, nt=500)
    solver = SolverFactory.create_solver("heat", grid,
                                         DirichletBC(0.0, 0.0), alpha=0.01)
    solver.set_initial_condition(lambda x: np.exp(-100 * (x - 0.5) ** 2))
    solver.solve()
    solver.visualize()

    # 一维波动方程
    print("\n【演示2】一维波动方程")
    grid = Grid(x_start=0.0, x_end=1.0, nx=201, t_start=0.0, t_end=2.0, nt=800)
    solver = SolverFactory.create_solver("wave", grid,
                                         DirichletBC(0.0, 0.0), c=1.0)

    def triangle_wave(x):
        u = np.zeros_like(x)
        u[x < 0.3] = x[x < 0.3] / 0.3
        mask = (x >= 0.3) & (x <= 0.6)
        u[mask] = (0.6 - x[mask]) / 0.3
        return u
    solver.set_initial_condition(triangle_wave)
    solver.solve()
    solver.visualize()

    # 二维泊松方程
    print("\n【演示3】二维泊松方程")
    grid = Grid(x_start=0.0, x_end=1.0, nx=51,
                y_start=0.0, y_end=1.0, ny=51)
    source = lambda x, y: -2.0 * np.pi**2 * np.sin(np.pi * x) * np.sin(np.pi * y)
    solver = SolverFactory.create_solver("poisson", grid,
                                         DirichletBC(0, 0, 0, 0),
                                         f_source=source, method="gauss_seidel")
    solver.solve()
    X, Y = grid.get_meshgrid()
    exact = np.sin(np.pi * X) * np.sin(np.pi * Y)
    print(f"  最大绝对误差: {np.max(np.abs(solver.solution - exact)):.4e}")
    solver.visualize(exact_solution=exact)

    print("\n全部演示完成！")


if __name__ == "__main__":
    main()
