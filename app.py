from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Travel Dashboard Registration</title>
  <style>
    body { font-family: Arial; background: #f7f7f7; margin: 0; padding: 0; }
    .container { width: 400px; margin: 50px auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px #ccc; }
    h2 { text-align: center; color: #0078D7; }
    input, select, button { width: 100%; padding: 10px; margin: 10px 0; border-radius: 5px; border: 1px solid #ccc; }
    button { background-color: #0078D7; color: white; border: none; cursor: pointer; }
    button:hover { background-color: #005fa3; }
  </style>
</head>
<body>
  <div class="container">
    <h2>Travel Dashboard Registration</h2>
    <form method="post">
      <label>Name:</label>
      <input type="text" name="name" required>
      <label>Email:</label>
      <input type="email" name="email" required>
      <label>Destination:</label>
      <select name="destination" required>
        <option value="">Select</option>
        <option>Paris</option>
        <option>Tokyo</option>
        <option>Goa</option>
        <option>Dubai</option>
      </select>
      <button type="submit">Register</button>
    </form>

    {% if submitted %}
    <h3>Thank you, {{ name }}!</h3>
    <p>Your registration for {{ destination }} is confirmed. A confirmation email has been sent to {{ email }}.</p>
    {% endif %}
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        destination = request.form["destination"]
        return render_template_string(HTML_PAGE, submitted=True, name=name, email=email, destination=destination)
    return render_template_string(HTML_PAGE, submitted=False)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
