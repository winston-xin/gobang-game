import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from app import GobangGame

def test_init_game():
    """测试游戏初始化"""
    game = GobangGame()
    assert game.size == 15
    assert len(game.board) == 15
    assert len(game.board[0]) == 15
    assert game.current_player == 1
    assert game.game_over == False
    assert game.winner == None

def test_reset_game():
    """测试游戏重置"""
    game = GobangGame()
    # 先进行一些操作
    game.board[0][0] = 1
    game.current_player = 2
    game.game_over = True
    game.winner = 1
    
    # 重置游戏
    game.reset_game()
    
    # 检查是否重置成功
    assert game.current_player == 1
    assert game.game_over == False
    assert game.winner == None
    assert game.board[0][0] == 0

def test_valid_move():
    """测试有效移动验证"""
    game = GobangGame()
    
    # 测试有效的空位移动
    assert game.is_valid_move(0, 0) == True
    
    # 测试无效的坐标
    assert game.is_valid_move(-1, 0) == False
    assert game.is_valid_move(0, -1) == False
    assert game.is_valid_move(15, 0) == False
    assert game.is_valid_move(0, 15) == False
    
    # 测试已被占用的位置
    game.board[0][0] = 1
    assert game.is_valid_move(0, 0) == False

def test_make_move():
    """测试执行落子"""
    game = GobangGame()
    
    # 测试有效落子
    assert game.make_move(0, 0) == True
    assert game.board[0][0] == 1
    assert game.current_player == 2  # 切换到白子
    
    # 测试无效落子
    assert game.make_move(0, 0) == False  # 同一位置不能重复落子
    assert game.make_move(-1, 0) == False  # 无效坐标

def test_check_winner_horizontal():
    """测试水平方向获胜检查"""
    game = GobangGame()
    
    # 在水平方向放置5个黑子
    for i in range(5):
        game.board[0][i] = 1
    
    # 检查最后一个落子位置是否获胜
    assert game.check_winner(0, 4) == True

def test_check_winner_vertical():
    """测试垂直方向获胜检查"""
    game = GobangGame()
    
    # 在垂直方向放置5个黑子
    for i in range(5):
        game.board[i][0] = 1
    
    # 检查最后一个落子位置是否获胜
    assert game.check_winner(4, 0) == True

def test_check_winner_diagonal():
    """测试对角线方向获胜检查"""
    game = GobangGame()
    
    # 在主对角线方向放置5个黑子
    for i in range(5):
        game.board[i][i] = 1
    
    # 检查最后一个落子位置是否获胜
    assert game.check_winner(4, 4) == True

def test_get_state():
    """测试获取游戏状态"""
    game = GobangGame()
    
    state = game.get_state()
    assert 'board' in state
    assert 'current_player' in state
    assert 'game_over' in state
    assert 'winner' in state
    assert 'size' in state
    
    assert state['size'] == 15
    assert state['current_player'] == 1
    assert state['game_over'] == False
    assert state['winner'] == None

if __name__ == '__main__':
    pytest.main([__file__])