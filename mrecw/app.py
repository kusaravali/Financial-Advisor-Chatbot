from flask import Flask, render_template, request, redirect, url_for, session, jsonify

# Database & models
from models.database import create_tables
from models.user_model import create_user, get_user
from models.finance_model import save_finance

# Business logic
from utils.helpers import extract_numbers
from services.finance_service import generate_advice

# -----------------------------------
# Flask App Configuration
# -----------------------------------
app = Flask(__name__)
app.secret_key = "secret123"   # required for session

# Create database tables at startup
create_tables()

# -----------------------------------
# LOGIN ROUTE
# -----------------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = get_user(username, password)
        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("chatbot"))
        else:
            return render_template("index.html", error="Invalid username or password")

    return render_template("index.html")

# -----------------------------------
# REGISTER ROUTE
# -----------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        try:
            create_user(
                request.form["username"],
                request.form["email"],
                request.form["password"]
            )
            return redirect(url_for("login"))
        except:
            return render_template("register.html", error="User already exists")

    return render_template("register.html")

# -----------------------------------
# CHATBOT PAGE
# -----------------------------------
@app.route("/chatbot")
def chatbot():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("chatbot.html")

# -----------------------------------
# CHAT BACKEND (FIXED & DEBUG-SAFE)
# -----------------------------------
@app.route("/chat", methods=["POST"])
def chat():
    if "user_id" not in session:
        return jsonify({"reply": "Please login again."})

    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"reply": "Invalid input received."})

    message = data["message"].lower()

    extracted = extract_numbers(message)

    if extracted:
        income, expenses, savings = extracted

        # Save to database
        save_finance(session["user_id"], income, expenses, savings)

        # Generate advice
        advice = generate_advice(income, expenses, savings)

        reply = (
            f"📊 Income: ₹{income}\n"
            f"💸 Expenses: ₹{expenses}\n"
            f"💰 Savings: ₹{savings}\n\n"
            f"💡 Advice: {advice}"
        )
    else:
        reply = (
            "❗ I couldn’t detect income and expenses.\n"
            "Please type like:\n"
            "My income is 40000 and expenses are 25000"
        )

    return jsonify({"reply": reply})

# -----------------------------------
# LOGOUT ROUTE (OPTIONAL BUT GOOD)
# -----------------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/invest")
def investbot():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("investbot.html")

@app.route("/finance_advice", methods=["POST"])
def finance_advice():
    if "user_id" not in session:
        return jsonify({"error": "Please login again."})
    data = request.get_json()
    income = int(data.get("income"))
    expenses = int(data.get("expenses"))
    instruments = data.get("investments")
    risk_tolerance = data.get("risk_tolerance")

    advice = generate_advice(income, expenses, instruments, risk_tolerance)
    return jsonify({"advice": advice})

# -----------------------------------
# MAIN
# -----------------------------------
if __name__ == "__main__":
    app.run(debug=True)
