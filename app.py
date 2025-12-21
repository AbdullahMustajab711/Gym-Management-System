from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.secret_key = "gym_secret"

members = []
plans = [
    {"name": "Basic", "price": 2000, "desc": "Gym Access"},
    {"name": "Standard", "price": 3500, "desc": "Gym + Cardio"},
    {"name": "Premium", "price": 5000, "desc": "All Access + Trainer"}
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/members", methods=["GET", "POST"])
def members_page():
    if request.method == "POST":
        members.append({
            "name": request.form["name"],
            "age": request.form["age"],
            "plan": request.form["plan"]
        })
        return redirect(url_for("members_page"))
    return render_template("members.html", members=members, plans=plans)

@app.route("/plans")
def plans_page():
    return render_template("plans.html", plans=plans)

if __name__ == "__main__":
    app.run(debug=True)
