#######################################################################
# Python x AI Agent
# Flask 框架
#
# [專案]
# 簡易網頁計算機
#
# 問題：請詳閱附件 ReadMe_simple-Calc.pdf 說明
#       寫個程式建立簡單計算機，提供：加(add)、乘(mul)、總和(sum)
#       的功能。
#       (add / mul 加或乘兩個數字；sum 可加總任意個數的數字)
#
#   1) 使用者可由網址欄以路徑 (/) 方式輸入，如：
#      http://127.0.0.1:5000/add/2/3
#      http://127.0.0.1:5000/mul/3/4
#      http://127.0.0.1:5000/sum/12/23.5/-78.3
#      
#   2) 計算結果顯示於網頁
#   3) 輸入未提供的運算方式，則顯示「不正確的運算子」
########################################################################

from flask import Flask, request

app = Flask(__name__)

@app.route('/add/<num1>/<num2>')
def add(num1, num2):
    try:
        num1 = float(num1)
        num2 = float(num2)
        result = num1 + num2
        # 格式化输出，整数显示为整数，浮点数显示为浮点数
        if num1 == int(num1):
            num1 = int(num1)
        if num2 == int(num2):
            num2 = int(num2)
        if result == int(result):
            result = int(result)
        return f'{num1}+{num2}={result}'
    except ValueError:
        return '不正確的運算子'

@app.route('/mul/<num1>/<num2>')
def mul(num1, num2):
    try:
        num1 = float(num1)
        num2 = float(num2)
        result = num1 * num2
        # 格式化输出，整数显示为整数，浮点数显示为浮点数
        if num1 == int(num1):
            num1 = int(num1)
        if num2 == int(num2):
            num2 = int(num2)
        if result == int(result):
            result = int(result)
        return f'{num1}*{num2}={result}'
    except ValueError:
        return '不正確的運算子'

@app.route('/sum/<path:numbers>')
def sum_numbers(numbers):
    try:
        # 将路径中的数字分割并转换为浮点数
        num_list = [float(x) for x in numbers.split('/')]
        result = sum(num_list)
        return str(result)
    except ValueError:
        return '不正確的運算子'

# 捕获所有其他未匹配的路由
@app.errorhandler(404)
def handle_404(e):
    # 从请求路径中提取运算符
    path = request.path.strip('/')
    if path:
        op = path.split('/')[0]
        return f'不正確的運算子 \'{op}\'', 200
    return '不正確的運算子', 200

if __name__ == '__main__':
    app.run(debug=True)

