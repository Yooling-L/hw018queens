\# hw01: 八皇后问题求解器



\## 项目简介

使用Python回溯法实现N皇后问题求解器，支持任意N的求解，并包含完整的单元测试与工程化结构，完成AI辅助编程作业要求。



\## 工程结构

hw01/

├── src/queens.py # 核心算法实现（回溯法求解 N 皇后）

├── tests/test\_queens.py # 单元测试（验证 4 皇后 / 8 皇后解数量）

├── prompt\_log.md # AI 交互日志（Bug 引入 - 定位 - 修复过程）

├── README.md # 项目说明文档

└── requirements.txt # 依赖声明（pytest）

\## 实现思路

\- \*\*回溯法\*\*：逐行放置皇后，每次检查是否与已放置皇后冲突（同列/同对角线）。

\- \*\*冲突检查\*\*：用`queens\[row]`记录每行皇后的列位置，快速判断冲突。

\- \*\*解生成\*\*：当所有行放置完毕时，将位置数组转换为棋盘字符串。



\## 运行与测试

\### 安装依赖

```bash

pip install -r requirements.txt

from src.queens import solve\_n\_queens

solutions = solve\_n\_queens(8)

print(f"8皇后问题共有{len(solutions)}个解")

pytest tests/ -v

---

