"""
CodeQL 练习文件：使用 Flask 外部输入作为污点源。
仅用于 GitHub Code scanning 练习，不要部署到生产环境。
"""

import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/calc")
def calculate():
    # request.args 是外部可控输入；eval 是危险执行点，可能触发代码注入告警
    expression = request.args.get("expr", "")
    return str(eval(expression))


@app.route("/user")
def get_user():
    user_id = request.args.get("id", "")
    conn = sqlite3.connect("demo.db")
    cursor = conn.cursor()

    # 外部输入直接拼进 SQL，可能触发 SQL 注入告警
    query = f"SELECT id, name FROM users WHERE id = {user_id}"
    cursor.execute(query)

    return str(cursor.fetchall())


@app.route("/cmd")
def run_command():
    command = request.args.get("cmd", "")

    # 外部输入进入 shell=True，可能触发命令注入告警
    return subprocess.call(command, shell=True)


if __name__ == "__main__":
    app.run(debug=False)
#（注：内容由AI生成）
