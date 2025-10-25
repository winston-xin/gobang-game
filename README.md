# Web五子棋游戏 | Web Gobang Game

一个基于Flask和JavaScript的Web版五子棋游戏。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com/)

## 🎮 功能特性 | Features

- 经典五子棋游戏规则实现
- 美观的棋盘界面设计
- 支持多种棋盘尺寸（13×13, 15×15, 17×17, 19×19）
- 实时显示当前玩家和游戏状态
- 获胜动画效果
- 响应式设计，适配移动设备
- 完整的API接口支持
- 详细的代码注释和文档

## 🚀 安装与运行 | Installation and Running

### 方法一：使用启动脚本（Windows）

```bash
# 双击运行 start_game.bat 文件
# 或在命令行中执行：
start_game.bat
```

### 方法二：手动安装和运行

1. 确保已安装Python 3.7+

2. 创建虚拟环境（可选但推荐）：
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

4. 启动游戏：
   ```bash
   python app.py
   ```

5. 在浏览器中访问：http://localhost:5001

## 🎯 游戏规则 | Game Rules

1. 黑子先行，双方轮流落子
2. 率先在横、竖或对角线上连成五子者获胜
3. 无法在已有棋子的位置落子

## 📁 项目结构 | Project Structure

```
gobang-game/
├── app.py              # Flask后端应用
├── requirements.txt    # Python依赖
├── start_game.bat      # Windows启动脚本
├── README.md           # 说明文档
├── tests/              # 测试文件
│   ├── test_gobang_game.py  # 核心逻辑测试
│   └── conftest.py     # 测试配置
└── templates/
    └── index.html      # 前端界面
```

## 🌐 API接口 | API Endpoints

### 游戏控制接口

- `GET /` - 游戏主页
- `POST /api/new_game` - 开始新游戏
  - 请求参数：`{"size": 15}` (可选，棋盘大小)
- `POST /api/move` - 执行落子
  - 请求参数：`{"row": 0, "col": 0}` (行和列坐标)
- `POST /api/reset` - 重置游戏
- `GET /api/state` - 获取游戏状态

### 响应格式

所有API响应都遵循统一的JSON格式：

```json
{
  "success": true,
  "state": {
    "board": [[0,0,0,...], [...]],  // 棋盘状态
    "current_player": 1,            // 当前玩家 (1=黑子, 2=白子)
    "game_over": false,             // 游戏是否结束
    "winner": null,                 // 获胜玩家
    "size": 15                      // 棋盘大小
  }
}
```

## 🛠 技术栈 | Tech Stack

- 后端：Python + Flask
- 前端：HTML5 + CSS3 + JavaScript
- 通信：AJAX (fetch API)
- 测试：pytest

## 🧪 测试 | Testing

项目包含完整的单元测试，可以使用pytest运行：

```bash
# 运行所有测试
pytest tests/

# 运行特定测试文件
pytest tests/test_gobang_game.py

# 生成覆盖率报告
coverage run -m pytest tests/
coverage report
```

## 📖 开发说明 | Development Guide

### 代码结构

1. 后端逻辑在 [app.py](app.py) 中实现
   - `GobangGame` 类：核心游戏逻辑
   - Flask路由：处理HTTP请求
2. 前端界面在 [templates/index.html](templates/index.html) 中实现
3. 游戏状态通过JSON在前后端之间传递

### 核心类说明

#### GobangGame 类

主要方法：
- `__init__(size)`: 初始化游戏
- `reset_game()`: 重置游戏状态
- `is_valid_move(row, col)`: 验证移动是否有效
- `make_move(row, col)`: 执行落子
- `check_winner(row, col)`: 检查获胜条件
- `get_state()`: 获取游戏状态

### 代码质量

- 完整的类型注释
- 详细的文档字符串
- 异常处理和日志记录
- 输入验证

## 🤝 贡献 | Contributing

欢迎任何形式的贡献！请遵循以下步骤：

1. Fork 项目
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交更改：`git commit -am 'Add your feature'`
4. 推送到分支：`git push origin feature/your-feature`
5. 创建 Pull Request

## 📄 许可证 | License

MIT License

---

<div align="center">
  <sub>用 ❤️ 制作，适合教育和学习用途</sub>
</div>