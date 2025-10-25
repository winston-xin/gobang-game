@echo off
echo 正在启动五子棋游戏...
echo 请确保已安装Python和Flask
echo.

REM 检查是否已安装虚拟环境
if not exist venv (
    echo 创建Python虚拟环境...
    python -m venv venv
    echo.
)

REM 激活虚拟环境
call venv\Scripts\activate

REM 检查是否已安装依赖
echo 检查并安装依赖...
pip install -r requirements.txt
echo.

REM 启动游戏
echo 启动五子棋游戏...
echo 游戏将在浏览器中打开: http://localhost:5001
echo 按 Ctrl+C 停止游戏
echo.
start http://localhost:5001
python app.py

REM 清理
call venv\Scripts\deactivate