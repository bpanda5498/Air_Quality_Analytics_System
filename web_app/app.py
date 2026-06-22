from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import pandas as pd
import plotly.express as px

app = Flask(__name__)

# 🔹 Database Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    # password="1234",
    password="Smruti@2004",
    database="aqi_project"
)

# 🔹 Home → Redirect to login
@app.route("/")
def home():
    return redirect(url_for("login"))

# =========================================================
# 🔹 SIGNUP PAGE
# =========================================================
@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        username = request.form["username"]
        password = request.form["password"]

        cursor = conn.cursor()

        sql = """
        INSERT INTO users(full_name, email, username, password)
        VALUES(%s, %s, %s, %s)
        """

        values = (full_name, email, username, password)

        cursor.execute(sql, values)
        conn.commit()

        return redirect(url_for("login"))

    return render_template("signup.html")

# =========================================================
# 🔹 LOGIN PAGE
# =========================================================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        cursor = conn.cursor()

        query = """
        SELECT * FROM users
        WHERE username=%s AND password=%s
        """

        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        if user:
            return redirect(url_for("dashboard"))

        else:
            return "Invalid Username or Password"

    return render_template("login.html")

# =========================================================
# 🔹 LOGOUT
# =========================================================
@app.route("/logout")
def logout():
    return redirect(url_for("login"))

# =========================================================
# 🔹 DASHBOARD
# =========================================================
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT city
        FROM air_quality_data
    """)

    cities = [row[0] for row in cursor.fetchall()]

    city = None
    data = None
    graph_html = None

    if request.method == "POST":

        city = request.form["city"]

        query = """
        SELECT city, date, aqi
        FROM air_quality_data
        WHERE city = %s
        ORDER BY date
        LIMIT 100
        """

        data = pd.read_sql(query, conn, params=[city])

        if not data.empty:

            fig = px.line(
                data,
                x="date",
                y="aqi",
                title=f"AQI Trend for {city}"
            )

            fig.update_layout(
                xaxis_title="Date",
                yaxis_title="AQI",
                template="plotly_dark"
            )

            graph_html = fig.to_html(full_html=False)

    return render_template(
        "index.html",
        cities=cities,
        tables=data.to_html(index=False)
        if data is not None and not data.empty
        else None,
        city=city,
        graph=graph_html
    )

# =========================================================
# 🔹 COMPARE CITIES
# =========================================================
@app.route("/compare", methods=["POST"])
def compare():

    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT city
        FROM air_quality_data
    """)

    cities = [row[0] for row in cursor.fetchall()]

    city1 = request.form["city1"]
    city2 = request.form["city2"]

    query = """
    SELECT city, date, aqi
    FROM air_quality_data
    WHERE city IN (%s, %s)
    ORDER BY date
    """

    data = pd.read_sql(query, conn, params=[city1, city2])

    # 🔹 Split Data
    data1 = data[data["city"] == city1]
    data2 = data[data["city"] == city2]

    table1 = data1.to_html(index=False)
    table2 = data2.to_html(index=False)

    # 🔹 Average AQI
    avg_data = data.groupby("city")["aqi"].mean().reset_index()

    avg1 = round(
        avg_data[avg_data["city"] == city1]["aqi"].values[0],
        2
    )

    avg2 = round(
        avg_data[avg_data["city"] == city2]["aqi"].values[0],
        2
    )

    # 🔹 Comparison Graph
    fig = px.line(
        data,
        x="date",
        y="aqi",
        color="city",
        title=f"AQI Comparison: {city1} vs {city2}"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="AQI",
        template="plotly_dark"
    )

    graph_html = fig.to_html(full_html=False)

    # 🔹 Pollution Result
    if avg1 > avg2:
        result = f"{city1} is more polluted than {city2}"

    else:
        result = f"{city2} is more polluted than {city1}"

    return render_template(
        "index.html",
        cities=cities,
        table1=table1,
        table2=table2,
        graph=graph_html,
        city1=city1,
        city2=city2,
        avg1=avg1,
        avg2=avg2,
        result=result
    )

# =========================================================
# 🔹 RUN APP
# =========================================================
if __name__ == "__main__":
    app.run(debug=True)