"""
SAST 练习文件：故意包含几种常见不安全写法。
仅用于 GitHub Code scanning / CodeQL 练习，不要部署到生产环境。
"""

import sqlite3
import subprocess

# 故意硬编码一个练习用密码，用于触发硬编码凭据类规则
DB_PASSWORD = "practice_only_not_a_real_secret_123"


def calculate(expression: str):
    # 危险写法：eval 会执行任意 Python 代码，可能触发代码注入告警
    return eval(expression)


def get_user(db_path: str, user_id: int):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 危险写法：SQL 语句使用 f-string 拼接，可能触发 SQL 注入告警
    query = f"SELECT id, name FROM users WHERE id = {user_id}"
    cursor.execute(query)

    return cursor.fetchall()


def run_system_command(command: str):
    # 危险写法：shell=True 且命令来自外部输入，可能触发命令注入告警
    return subprocess.call(command, shell=True)


if __name__ == "__main__":
    print("SAST practice file loaded. Do not run untrusted input.")
#（注：内容由AI生成）
