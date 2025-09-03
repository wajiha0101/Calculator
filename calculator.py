from  flask import Flask,request,render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculator',methods=['GET','POST'])
def calculator():
    result = None
    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            operations = request.form.get('operations')
            if operations == 'add':
                result = num1 + num2
            elif operations == 'subtract':
                result = num1 - num2
            elif operations == 'multiply':
                result = num1 * num2
            elif operations == 'divide':
                if num2 == 0:
                    return render_template('index.html', result="Error: Division by zero")
                else:
                    result = num1 / num2
            else:
                return render_template('index.html', result="Error: Invalid operation")
        except ValueError:
            return render_template('index.html', result="Error: Invalid input")
        except Exception as e:
            result = f"Error: {str(e)}"
            
        return render_template('index.html', result=result)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
