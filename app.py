from flask import Flask, render_template, jsonify, request
import json
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class GobangGame:
    """五子棋游戏核心逻辑类
    
    实现五子棋游戏的核心规则和状态管理
    """
    def __init__(self, size=15):
        """初始化五子棋游戏
        
        Args:
            size (int): 棋盘大小，默认为15
        """
        self.size = size
        self.reset_game()
    
    def reset_game(self):
        """重置游戏状态
        
        初始化棋盘和游戏状态，为新游戏做准备
        """
        # 初始化棋盘，0表示空位，1表示黑子，2表示白子
        self.board = [[0 for _ in range(self.size)] for _ in range(self.size)]
        self.current_player = 1  # 1为黑子，2为白子
        self.game_over = False
        self.winner = None
        self.move_history = []
    
    def is_valid_move(self, row, col):
        """检查移动是否有效
        
        Args:
            row (int): 行坐标
            col (int): 列坐标
            
        Returns:
            bool: 移动是否有效
        """
        # 检查游戏是否已结束
        if self.game_over:
            return False
        
        # 检查坐标是否在有效范围内
        if not isinstance(row, int) or not isinstance(col, int):
            return False
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            return False
            
        # 检查该位置是否为空
        return self.board[row][col] == 0
    
    def make_move(self, row, col):
        """执行落子
        
        Args:
            row (int): 行坐标
            col (int): 列坐标
            
        Returns:
            bool: 落子是否成功
        """
        # 验证移动是否有效
        if not self.is_valid_move(row, col):
            logger.warning(f"无效的落子位置: ({row}, {col})")
            return False
        
        # 执行落子
        self.board[row][col] = self.current_player
        self.move_history.append((row, col, self.current_player))
        logger.info(f"玩家 {self.current_player} 在 ({row}, {col}) 落子")
        
        # 检查是否获胜
        if self.check_winner(row, col):
            self.game_over = True
            self.winner = self.current_player
            logger.info(f"玩家 {self.current_player} 获胜！")
        else:
            # 切换玩家
            self.current_player = 3 - self.current_player  # 1->2, 2->1
            logger.info(f"切换到玩家 {self.current_player}")
        
        return True
    
    def check_winner(self, row, col):
        """检查是否有玩家获胜
        
        从最新落子位置开始，检查四个方向（水平、垂直、两个对角线）
        是否有连续五个相同颜色的棋子
        
        Args:
            row (int): 最新落子的行坐标
            col (int): 最新落子的列坐标
            
        Returns:
            bool: 是否有玩家获胜
        """
        player = self.board[row][col]
        if player == 0:
            return False
            
        # 四个方向：水平、垂直、两个对角线
        directions = [
            [(0, 1), (0, -1)],   # 水平
            [(1, 0), (-1, 0)],   # 垂直
            [(1, 1), (-1, -1)],  # 主对角线
            [(1, -1), (-1, 1)]   # 副对角线
        ]
        
        # 检查每个方向
        for direction_pair in directions:
            count = 1  # 包含当前落子
            
            # 正向检查
            dx, dy = direction_pair[0]
            r, c = row + dx, col + dy
            while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
                count += 1
                r, c = r + dx, c + dy
            
            # 反向检查
            dx, dy = direction_pair[1]
            r, c = row + dx, col + dy
            while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
                count += 1
                r, c = r + dx, c + dy
            
            # 如果连续棋子数达到5个，则获胜
            if count >= 5:
                logger.info(f"玩家 {player} 在方向 {direction_pair} 上获胜")
                return True
                
        return False
    
    def get_state(self):
        """获取游戏状态
        
        返回当前游戏的完整状态信息，用于前端渲染和API响应
        
        Returns:
            dict: 包含棋盘状态、当前玩家、游戏结束状态等信息的字典
        """
        return {
            'board': self.board,
            'current_player': self.current_player,
            'game_over': self.game_over,
            'winner': self.winner,
            'size': self.size
        }

# 全局游戏实例
game = GobangGame()

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/api/new_game', methods=['POST'])
def new_game():
    """开始新游戏
    
    根据请求参数创建新的五子棋游戏
    
    Request JSON:
        size (int, optional): 棋盘大小，默认为15
        
    Returns:
        JSON: 包含操作结果和游戏状态的响应
    """
    global game
    try:
        data = request.get_json()
        if data is None:
            size = 15
        else:
            size = data.get('size', 15)
        
        # 限制棋盘大小范围
        if size < 10:
            size = 10
        elif size > 19:
            size = 19
        
        game = GobangGame(size)
        logger.info(f"创建新游戏，棋盘大小: {size}")
        
        return jsonify({
            'success': True,
            'state': game.get_state()
        })
    except Exception as e:
        logger.error(f"创建新游戏时出错: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/move', methods=['POST'])
def make_move():
    """执行落子
    
    在指定位置执行落子操作
    
    Request JSON:
        row (int): 行坐标
        col (int): 列坐标
        
    Returns:
        JSON: 包含操作结果、游戏状态和消息的响应
    """
    global game
    try:
        data = request.get_json()
        if data is None:
            return jsonify({
                'success': False,
                'error': '请求数据为空'
            }), 400
            
        row = data.get('row')
        col = data.get('col')
        
        # 验证参数
        if row is None or col is None:
            return jsonify({
                'success': False,
                'error': '缺少必要的参数: row, col'
            }), 400
        
        success = game.make_move(row, col)
        
        return jsonify({
            'success': success,
            'state': game.get_state(),
            'message': '落子成功！' if success else '无效落子！'
        })
    except Exception as e:
        logger.error(f"执行落子时出错: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/reset', methods=['POST'])
def reset_game():
    """重置当前游戏
    
    重置游戏状态，保留当前棋盘大小
    
    Returns:
        JSON: 包含操作结果和游戏状态的响应
    """
    global game
    try:
        game.reset_game()
        logger.info("游戏已重置")
        
        return jsonify({
            'success': True,
            'state': game.get_state()
        })
    except Exception as e:
        logger.error(f"重置游戏时出错: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/state')
def get_state():
    """获取游戏状态
    
    返回当前游戏的完整状态信息
    
    Returns:
        JSON: 包含游戏状态的响应
    """
    global game
    try:
        return jsonify(game.get_state())
    except Exception as e:
        logger.error(f"获取游戏状态时出错: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)