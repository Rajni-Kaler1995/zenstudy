
# from flask import Flask, render_template, request

# app = Flask(__name__)

# @app.route("/")
# def login():
#     return render_template("login.html")

# @app.route("/setup")
# def setup():
#     username = request.args.get("username")
#     return render_template("setup.html", username=username)

# @app.route("/dashboard", methods=["GET", "POST"])
# def dashboard():
#     career = request.form.get("career")
#     language = request.form.get("language")

#     return render_template(
#         "dashboard.html",
#         career=career,
#         language=language
#     )


# if __name__ == "__main__":
#     app.run(debug=True)
from flask import Flask, render_template, request, send_from_directory

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/setup")
def setup():
    username = request.args.get("username")
    return render_template("setup.html", username=username)

# ✅ React Dashboard Route
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    return send_from_directory('static/dashboard', 'index.html')

if __name__ == "__main__":
    app.run(port=5000, debug=True)
