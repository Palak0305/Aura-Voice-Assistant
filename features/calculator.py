import math
import re

def calculate_expression(command):
    try:
        expression = command.replace("calculate", "").lower().strip()

        expression = expression.replace("what is", "")
        expression = expression.replace("by", "")
        expression = expression.replace("the", "")

        expression = expression.replace("plus", "+")
        expression = expression.replace("minus", "-")
        expression = expression.replace("into", "*")
        expression = expression.replace("multiplied", "*")
        expression = expression.replace("times", "*")
        expression = expression.replace("divided", "/")

        expression = expression.replace("power", "**")

        if "square root" in expression:
            num = re.findall(r'\d+', expression)
            if num:
                return math.sqrt(float(num[0]))

        if "percent of" in expression:
            parts = expression.split("percent of")
            num1 = float(parts[0].strip())
            num2 = float(parts[1].strip())
            return (num1 / 100) * num2

        result = eval(expression)
        return result

    except Exception as e:
        print("Calculation Error:", e)
        return None