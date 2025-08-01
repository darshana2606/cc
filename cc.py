from flask import Flask, render_template, request

app = Flask(__name__)

conversion_rates = {
    'USD': 1.0,
    'INR': 82.5,
    'EUR': 0.92,
    'CAD': 1.33,
    'HKD': 7.85,
    'KPW': 900.0
}

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        try:
            amount = float(request.form.get('amount', 0))
            from_curr = request.form.get('fromCurrency')
            to_curr = request.form.get('toCurrency')

            if from_curr not in conversion_rates or to_curr not in conversion_rates:
                result = "Unsupported currency."
            else:
                amount_in_usd = amount / conversion_rates[from_curr]
                converted_amount = amount_in_usd * conversion_rates[to_curr]
                result = f"{amount} {from_curr} = {converted_amount:.2f} {to_curr}"
        except ValueError:
            result = "Please enter a valid number."

    return render_template('cc.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
