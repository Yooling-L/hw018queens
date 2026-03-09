def solve_n_queens(n: int) -> list[list[str]]:
    """
    求解N皇后问题，返回所有合法的棋盘布局
    :param n: 棋盘边长（皇后数量）
    :return: 所有解的列表，每个解是一个字符串列表（每行一个字符串）
    """
    results = []
    queens = [-1] * n  # queens[row] = 第row行皇后所在的列

    def is_valid(row: int, col: int) -> bool:
        """检查在(row, col)放置皇后是否与之前的皇后冲突"""
        for i in range(row):
            # 同列 或 同对角线（行差=列差的绝对值）
            if queens[i] == col or abs(row - i) == abs(col - queens[i]):
                return False
        return True

    def backtrack(row: int):
        """回溯法逐行放置皇后"""
        if row == n:
            # 生成棋盘字符串
            board = []
            for r in range(n):
                line = ['.'] * n
                line[queens[r]] = 'Q'
                board.append(''.join(line))
            results.append(board)
            return
        # 尝试当前行的所有列
        for col in range(n):
            if is_valid(row, col):
                queens[row] = col
                backtrack(row + 1)
                queens[row] = -1  # 回溯

    backtrack(0)
    return results

# 测试示例（可选）
if __name__ == "__main__":
    solutions_8 = solve_n_queens(8)
    print(f"8皇后问题共有 {len(solutions_8)} 个解")
    # 打印第一个解示例
    print("\n第一个解：")
    for line in solutions_8[0]:
        print(line)