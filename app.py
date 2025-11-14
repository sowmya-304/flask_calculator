from flask import Flask, render_template, request

app = Flask(__name__)

class Calculator:
    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b
    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero"
        return a / b

calc = Calculator()

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        a = float(request.form["num1"])
        b = float(request.form["num2"])
        operation = request.form["operation"]

        if operation == "add": result = calc.add(a, b)
        elif operation == "sub": result = calc.subtract(a, b)
        elif operation == "mul": result = calc.multiply(a, b)
        elif operation == "div": result = calc.divide(a, b)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
