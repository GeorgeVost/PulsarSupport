from flask import Flask, request, render_template_string

app = Flask(__name__)

tickets = []

# Home / Landing Page
@app.route("/")
def home():
    return render_template_string("""
<html>
<head>
<title>PulsarSupport</title>
<style>
body{
    font-family:Arial;
    background:#5b21b6;
    color:white;
    margin:0;
    padding:0;
    text-align:center;
}
nav{
    background:#4c1d95;
    padding:20px;
}
nav a{
    color:white;
    margin:15px;
    text-decoration:none;
    font-weight:bold;
}
header{
    padding:100px 20px;
    background:#6b21a8;
}
h1{
    font-size:60px;
    margin-bottom:10px;
}
p{
    font-size:20px;
    max-width:700px;
    margin:auto;
}
button{
    padding:15px 30px;
    font-size:18px;
    border:none;
    border-radius:8px;
    background:white;
    color:#5b21b6;
    cursor:pointer;
    margin:10px;
    transition: all 0.3s;
}
button:hover{
    background:#d8b4fe;
    color:#4c1d95;
}
section{
    padding:80px 20px;
}
</style>
</head>
<body>
<nav>
<a href="/">Home</a>
<a href="/ticket">Submit Ticket</a>
<a href="/dashboard">Employee Dashboard</a>
</nav>

<header>
<h1>PulsarSupport</h1>
<p>The elite outsourced support platform for startups.<br>
We handle customer issues so founders can focus on building their products.</p>
<a href="/ticket"><button>Create Support Ticket</button></a>
</header>

<section>
<h2>Why PulsarSupport?</h2>
<p>Fast-growing startups need support without the headache.<br>
We provide professional customer service, bug reporting, and technical assistance — instantly and remotely.</p>
</section>

</body>
</html>
""")

# Ticket Submission
@app.route("/ticket")
def ticket():
    return render_template_string("""
<h2>Create Support Ticket</h2>
<form action="/submit" method="post">
Name:<br>
<input name="name" required><br><br>
Email:<br>
<input name="email" type="email" required><br><br>
Issue:<br>
<textarea name="issue" rows="6" cols="50" required></textarea><br><br>
Priority:<br>
<select name="priority">
<option>Low</option>
<option>Medium</option>
<option>High</option>
</select><br><br>
<button type="submit">Submit Ticket</button>
</form>
<br>
<a href="/">Return Home</a>
""")

# Handle Ticket Submission
@app.route("/submit", methods=["POST"])
def submit():
    tickets.append({
        "name": request.form["name"],
        "email": request.form["email"],
        "issue": request.form["issue"],
        "priority": request.form["priority"],
        "status": "Open"
    })
    return "<h3>Ticket submitted successfully!</h3><a href='/'>Return Home</a>"

# Employee Dashboard
@app.route("/dashboard")
def dashboard():
    page = "<h1>Employee Dashboard</h1>"
    if not tickets:
        page += "<p>No tickets yet.</p>"
    for t in tickets:
        page += f"<hr><b>{t['name']}</b> ({t['email']})<br>Priority: {t['priority']}<br>Status: {t['status']}<br>Issue: {t['issue']}"
    return page

if __name__ == "__main__":
    app.run()
    