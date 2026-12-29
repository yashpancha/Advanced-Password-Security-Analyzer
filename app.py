from flask import Flask, render_template, request
from database.db import create_table, save_analysis, get_history
from html import escape

from analyzer.strength import analyze_password
from analyzer.entropy import calculate_entropy
from analyzer.common_passwords import check_common_password
from analyzer.patterns import detect_patterns
from generator.password_generator import generate_password
from flask import send_file
from reports.pdf_report import generate_pdf
from pathlib import Path
app = Flask(__name__)
create_table()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():


    password = request.form.get("password", "")

    result = analyze_password(password)
    entropy = calculate_entropy(password)
    common = check_common_password(password)
    patterns = detect_patterns(password)

    checks = ""

    for name, status in result["checks"].items():
        color = "#22c55e" if status else "#ef4444"
        label = "PASS" if status else "FAIL"
        checks += f'<p style="color:{color}; font-weight:bold;">{escape(name)}: {label}</p>'

    suggestions = ""

    for item in result["feedback"]:
        suggestions += f"<li>{escape(str(item))}</li>"

    pattern_list = ""

    for item in patterns:
        pattern_list += f"<li>{escape(str(item))}</li>"
    common_status = (
        "Common password detected!"
        if common else "Not found in demo list"
    )
    if result["score"] <= 25:
        risk_level = "Critical Risk"
    elif result["score"] <= 50:
        risk_level = "High Risk"
    elif result["score"] <= 75:
        risk_level = "Medium Risk"
    else:
        risk_level = "Low Risk"

        save_analysis(
        result["score"],
        result["strength"],
        risk_level
    )

    generate_pdf(
        result["score"],
        result["strength"],
        risk_level,
        entropy,
        common_status,
        patterns,
        result["feedback"]
    )
       

    return f"""
    
    <!DOCTYPE html>
    <html>
    <head>
        <title>Password Security Report</title>
        <link rel="stylesheet" href="/static/result.css">
    </head>

    <body>
    <div class="report-container">

        <h1>Password Security Report</h1>

        <h2>Strength: {escape(result['strength'])}</h2>
<h2>Risk Level: {risk_level}</h2>
        <h2>Score: {result['score']}/100</h2>

        <div style="background:#334155; height:12px; border-radius:10px; overflow:hidden;">
            <div style="width:{result['score']}%; height:12px; background:#22c55e;"></div>
        </div>

        <h2>Entropy: {entropy} bits</h2>

        <h2>Security Checks</h2>
        {checks}

        <h2>Common Password Check</h2>
        <p>{common_status}</p>

        <h2>Pattern Detection</h2>
        <ul>{pattern_list}</ul>

        <h2>Suggestions</h2>
        <ul>{suggestions}</ul>
<a href="/download-report">Download PDF Report</a>
        <a href="/">Go Back</a>

    </div>
    </body>
    </html>
    """


@app.route("/generate", methods=["POST"])
def generate():

    try:
        length = int(request.form.get("length", 16))
    except (TypeError, ValueError):
        length = 16

    if length not in [12, 16, 20, 24, 32]:
        length = 16

    password = generate_password(length)

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Generated Password</title>
    </head>

    <body style="background:#0f172a;color:white;
    font-family:Arial;text-align:center;padding:50px 15px;">

        <div style="background:#1e293b;max-width:500px;
        margin:auto;padding:30px;border-radius:15px;">

            <h1>Generated Secure Password</h1>

            <p>Password Length: {length}</p>

            <p id="password" style="background:#0f172a;
            padding:15px;border-radius:8px;overflow-wrap:anywhere;">
                {escape(password)}
            </p>

            <button onclick="copyPassword()">
                Copy Password
            </button>

            <p id="message"></p>

            <a href="/" style="color:#60a5fa;">Go Back</a>

            <form method="POST" action="/generate">
                <input type="hidden" name="length" value="{length}">
                <button type="submit">Generate Again</button>
            </form>

        </div>

        <script>
            async function copyPassword() {{
                const password = document.getElementById("password").textContent.trim();

                try {{
                    await navigator.clipboard.writeText(password);
                    document.getElementById("message").textContent = "Password copied!";
                }} catch (error) {{
                    document.getElementById("message").textContent = "Copy unavailable.";
                }}
            }}
        </script>

    </body>
    </html>
    """

@app.route("/history")
def history():
    records = get_history()

    rows = ""
    for record in records:
        rows += f"""
        <tr>
            <td>{record['id']}</td>
            <td>{record['score']}/100</td>
            <td>{escape(record['strength'])}</td>
            <td>{escape(record['risk_level'])}</td>
            <td>{record['created_at']}</td>
        </tr>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Analysis History</title>
        <link rel="stylesheet" href="/static/result.css">
    </head>
    <body>
        <div class="report-container">
            <h1>Analysis History</h1>
            <table border="1" cellpadding="10">
                <tr>
                    <th>ID</th>
                    <th>Score</th>
                    <th>Strength</th>
                    <th>Risk Level</th>
                    <th>Date</th>
                </tr>
                {rows}
            </table>
            <p><a href="/">Go Back</a></p>
        </div>
    </body>
    </html>
    """
@app.route("/download-report")
def download_report():
    file_path = Path(__file__).parent / "reports" / "password_security_report.pdf"

    if not file_path.exists():
        return "Please analyze a password first.", 404

    return send_file(
        file_path,
        as_attachment=True,
        download_name="Password_Security_Report.pdf"
    )
if __name__ == "__main__":
    app.run(debug=True)