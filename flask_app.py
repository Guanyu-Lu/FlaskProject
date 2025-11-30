from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    """Render the default home page."""
    return 'Hello World!'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    """Render a greeting message."""
    return f"<h1>Hello {name}</h1>"


def convert_celsius_to_fahrenheit(celsius):
    """convert celsius to fahrenheit."""
    return celsius * 9.0 / 5 + 32


def convert_fahrenheit_to_celsius(fahrenheit):
    """convert fahrenheit to celsius."""
    return 5 / 9 * (fahrenheit - 32)


@app.route('/convert/<celsius>')
def convert_routine(celsius):
    """Render the result of converting Celsius to Fahrenheit."""
    try:
        celsius_float = float(celsius)
        fahrenheit_val = convert_celsius_to_fahrenheit(celsius_float)
        return f"<h1>{celsius_float:.2f} C = {fahrenheit_val:.2f} F</h1>"
    except ValueError:
        return "<h1>Invalid input. Please enter a number.</h1>"


@app.route('/f/<fahrenheit>')
def convert_f_to_c_routine(fahrenheit):
    """Render the result of converting Fahrenheit to Celsius."""
    try:
        fahrenheit_float = float(fahrenheit)
        celsius_val = convert_fahrenheit_to_celsius(fahrenheit_float)
        return f"<h1>{fahrenheit_float:.2f} F = {celsius_val:.2f} C</h1>"
    except ValueError:
        return "<h1>Invalid input. Please enter a number.</h1>"


if __name__ == '__main__':
    app.run()
