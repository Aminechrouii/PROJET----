from flask import Flask, render_template


# 1. Initialize the Flask application instance
app = Flask(__name__) 

# 2. Define the main route (http://127.0.0.1:5000/)
@app.route('/') 
def home():
    # This string is what the user's browser will display
    return "Hello World! This is the homepage."

# 3. Define a second route (http://127.0.0.1:5000/test)
@app.route('/test')
def test_page():
    # Use print() to see where the server output goes (your terminal)
    print("--- Test page visited! ---") 
    return "This is a simple test route."

@app.route('/data-test')
def data_test_route():
    # 1. Define simple Python data (simulating data from your DAO)
    message_text = "Data successfully passed from Flask!"
    task_list = ["Setup database connection", "Design user profile page", "Implement login logic"]
    
    # 2. Use render_template to locate the file and pass the variables
    # The names here (message, tasks) must match the names used in the HTML!
    return render_template(
        'test_vars.html', 
        message=message_text,
        tasks=task_list
    )
# 4. Initiate the Server
if __name__ == '__main__':
    # Starts the server on http://127.0.0.1:5000/
    app.run(debug=True)