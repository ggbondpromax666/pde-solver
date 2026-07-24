# 偏微分方程数值求解系统

基于面向对象架构的偏微分方程（PDE）数值求解系统，使用有限差分法（FDM）求解三类典型偏微分方程。

## 支持的方程

| 方程类型 | 数学形式 | 数值方法 | 求解器 |
|---------|---------|---------|--------|
| 热传导方程（抛物型） | ∂u/∂t = α∇²u | 显式欧拉 | `HeatSolver` |
| 波动方程（双曲型） | ∂²u/∂t² = c²∇²u | 中心差分 | `WaveSolver` |
| 泊松方程（椭圆型） | ∇²u = f | Jacobi / Gauss-Seidel 迭代 | `PoissonSolver` |

## 类的设计

共 **9 个类**，含 2 个抽象基类和 1 个工厂类：

```
BoundaryCondition (ABC)
├── DirichletBC       # 第一类边界条件
└── NeumannBC         # 第二类边界条件

PDESolver (ABC)
├── HeatSolver        # 热传导方程
├── WaveSolver        # 波动方程
└── PoissonSolver     # 泊松方程

Grid                  # 离散化网格
SolverFactory         # 求解器工厂
```

## 设计模式

- **工厂模式**：`SolverFactory.create_solver(type)` 根据类型创建求解器
- **模板方法模式**：`PDESolver` 定义求解流程骨架，子类实现具体离散格式
- **策略模式**：`PoissonSolver` 支持 Jacobi / Gauss-Seidel 运行时切换

## 快速开始

### 环境要求

- Python 3.8+
- NumPy
- Matplotlib

### 安装与运行

```bash
git clone https://github.com/ggbondpromax666/pde-solver.git
cd pde-solver
pip install numpy matplotlib
python main.py
```

### 运行效果

`main.py` 将依次演示三种方程求解并生成可视化图表：
- 热传导方程：温度分布曲线 + 时空热图
- 波动方程：弦位移曲线 + 时空图
- 泊松方程：数值解 / 解析解 / 误差分布三栏对比

## 项目结构

```
pde_solver/
├── main.py                 # 程序入口
├── README.md               # 项目说明
├── LICENSE                 # MIT 许可证
├── .gitignore              # Git 忽略规则
├── src/
│   ├── __init__.py
│   ├── grid.py             # 网格离散化
│   ├── boundary.py         # 边界条件（Dirichlet / Neumann）
│   ├── pde_solver.py       # 求解器抽象基类
│   ├── heat_solver.py      # 热传导方程求解器
│   ├── wave_solver.py      # 波动方程求解器
│   ├── poisson_solver.py   # 泊松方程求解器
│   └── solver_factory.py   # 求解器工厂
└── doc/
    ├── 说明文档.pdf
    └── AI辅助记录.pdf
```

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件。
