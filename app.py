from flask import Flask, render_template, request, redirect, url_for


# Initialize the Flask application instance
app = Flask(__name__,template_folder='TEMPLATES') 

# Define the main route (http://localhost:5000/)
@app.route('/') 
def home():
    # This string is what the user's browser will display
    return render_template("index.html")

@app.route('/register', methods=['GET', 'POST'])
def register_handler():
    # 1. GET Request (User clicking link from homepage)
    if request.method == 'GET':
        role = request.args.get('role')

        if role in ('owner', 'sitter'):
            # Render the registration form (register.html works for both roles)
            return render_template('register.html', title=f'Register as {role.title()}')
        else:
            # If no role is specified, send them back to the homepage
            return redirect(url_for('home'))

    # 2. POST Request (User submitting the form)
    elif request.method == 'POST':
        # Your backend colleagues will handle this:
        # 1. Gather all form data from request.form
        # 2. Validate passwords, hash them, and save to DB/JSON
        # 3. Redirect to login page or profile page
        print("Registration form submitted! Data needs to be saved by the backend team.")
        return redirect(url_for('home')) # Redirect placeholder
    

if __name__ == '__main__':
    # Starts the server on http://localhost:5000/
    app.run(debug=True)