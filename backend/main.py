from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = ""

    if request.method == "POST":
        a = float(request.form["a"])
        op = request.form["op"]
        b = float(request.form["b"])

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = "0으로 나눌 수 없습니다." if b == 0 else a / b
        else:
            result = "잘못된 연산자입니다."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)