import ast
import operator
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)

_ALLOWED_BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_ALLOWED_UNARYOPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _safe_eval(node):
    if isinstance(node, ast.Expression):
        return _safe_eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINOPS:
        return _ALLOWED_BINOPS[type(node.op)](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARYOPS:
        return _ALLOWED_UNARYOPS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("不支持的表达式")


@app.route("/calc")
def calculate():
    expression = request.args.get("expr", "")
    try:
        result = _safe_eval(ast.parse(expression, mode="eval"))
    except (SyntaxError, ValueError, ZeroDivisionError, TypeError):
        return "无效表达式", 400
    return str(result)



@app.route("/user")
def get_user():
    user_id = request.args.get("id", "")
    conn = sqlite3.connect("demo.db")
    cursor = conn.cursor()

       # 使用参数化查询，避免把外部输入拼进 SQL
    query = "SELECT id, name FROM users WHERE id = ?"
    cursor.execute(query, (user_id,))


    return str(cursor.fetchall())

@app.route("/cmd")
def run_command():
    # 练习环境中不通过 Web 接口执行系统命令，避免命令注入
    return "command execution disabled in practice", 403


@app.route("/test-vuln")
def test_vuln():
    expr = request.args.get("expr", "")
    return str(eval(expr))



if __name__ == "__main__":
    app.run(debug=False)
#（注：内容由AI生成）
