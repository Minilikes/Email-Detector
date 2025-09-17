# Import necessary components from the Flask library
from flask import Flask, render_template, request

# Import the main function from our checker.py file
from checker import run_checks

# Initialize the Flask application
app = Flask(__name__)


# Define the route for the homepage. 
# This function will run when a user visits the root URL ("/").
@app.route('/')
def index():
    """Renders the main page with the email submission form."""
    return render_template('index.html')


# Define the route that handles the form submission.
# It only accepts POST requests, which is how HTML forms send data.
@app.route('/check', methods=['POST'])
def check():
    """
    Receives the email from the form, runs the checks, 
    and displays the results.
    """
    # 1. Get the email address submitted in the form from 'index.html'
    email = request.form['email']
    
    # 2. Call our master function from checker.py to perform the OSINT scan
    #    and get the results.
    results = run_checks(email)
    
    # 3. Render the 'results.html' page, passing the email and the results
    #    data to the template so it can be displayed.
    return render_template('results.html', email=email, results=results)


# This is the standard entry point for running a Python script.
# The 'debug=True' argument provides helpful error messages in the browser
# and automatically reloads the server when you save changes.
if __name__ == '__main__':
    app.run(debug=True)