@echo off
set GIT_PATH="C:\Program Files\Git\bin\git.exe"

if not exist %GIT_PATH% (
    echo 错误：未找到 git.exe
    echo 请检查 Git 是否安装在 C:\Program Files\Git\
    pause
    exit /b 1
)

cd /d "C:\Users\Lenovo\OneDrive\Desktop\小学期\pde_solver"

echo ==============================================
echo 1. 初始化 Git 仓库...
echo ==============================================
%GIT_PATH% init

echo.
echo ==============================================
echo 2. 配置用户信息...
echo ==============================================
%GIT_PATH% config user.name "ggbondpromax666"
%GIT_PATH% config user.email "1423708148@qq.com"

echo.
echo ==============================================
echo 3. 创建 .gitignore...
echo ==============================================
echo __pycache__/ > .gitignore
echo *.pyc >> .gitignore

echo.
echo ==============================================
echo 4. 添加文件...
echo ==============================================
%GIT_PATH% add .

echo.
echo ==============================================
echo 5. 提交...
echo ==============================================
%GIT_PATH% commit -m "feat: 偏微分方程数值求解系统"

echo.
echo ==============================================
echo 6. 关联远程仓库...
echo ==============================================
%GIT_PATH% remote add origin https://github.com/ggbondpromax666/pde-solver.git
%GIT_PATH% branch -M main

echo.
echo ==============================================
echo 7. 推送到 GitHub...
echo ==============================================
echo.
echo ============ 重要：需要输入密码 ============
echo 如果开启了两步验证，请使用 Personal Access Token
echo Token 获取地址：https://github.com/settings/tokens
echo 勾选 repo 权限，复制生成的 token 后粘贴到下方
echo ==============================================
echo.
%GIT_PATH% push https://ggbondpromax666@github.com/ggbondpromax666/pde-solver.git main

echo.
echo ==============================================
echo 操作完成！
echo ==============================================
pause
