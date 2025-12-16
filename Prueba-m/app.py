from flask import Flask, render_template, request


app = Flask(__name__)

def calculate(num1, num2, operation):
    """Realiza la operación matemática especificada."""
    try:
        a = float(num1)
        b = float(num2)

        if operation == 'add':
            result = a + b
            op_symbol = '+'
        elif operation == 'subtract':
            result = a - b
            op_symbol = '-'
        elif operation == 'multiply':
            result = a * b
            op_symbol = '×'
        elif operation == 'divide':
            if b == 0:
                return "Error: División por cero", ""
            result = a / b
            op_symbol = '÷'
        else:
            return "Error: Operación no válida", ""

        if abs(result - round(result)) < 1e-9: 
            result = int(round(result))
        else:
            result = round(result, 5) 
            
        return result, op_symbol
        
    except ValueError:
        return "Error: Entrada no numérica", ""
    except Exception as e:
        return f"Error inesperado: {e}", ""


@app.route('/', methods=['GET', 'POST'])
def index():
    """Ruta principal de la calculadora."""
    result = None
    num1 = ''
    num2 = ''
    op_symbol = ''
    error = None 

    if request.method == 'POST':
        posted_num1 = request.form.get('num1', '')
        posted_num2 = request.form.get('num2', '')
        operation = request.form.get('operation')
        
        calculated_result, op_symbol = calculate(posted_num1, posted_num2, operation)
        
        if isinstance(calculated_result, str): 
            error = calculated_result
            num1 = posted_num1
            num2 = posted_num2
            result = None
        else:

            result = calculated_result
            num1 = posted_num1
            num2 = posted_num2
            error = None 
            
    return render_template(
        'calculadora.html', 
        result=result, 
        num1=num1, 
        num2=num2, 
        op_symbol=op_symbol,
        error=error
    )

if __name__ == '__main__':
    app.run(debug=True)