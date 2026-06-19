from flask import Flask, request, render_template_string

app = Flask(name)

QUESTIONS = {
    "What is the capital of France?": "Paris",
    "What is 2 + 2?": "4",
    "Which planet is known as the Red Planet?": "Mars"
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>CBT Quiz</title>
</head>
<body>
    <h1>Simple CBT Quiz</h1>

    <form action="/submit" method="POST">
        {% for question in questions %}
            <p>{{ loop.index }}. {{ question }}</p>
            <input type="text" name="q{{ loop.index }}" required><br><br>
        {% endfor %}
        <button type="submit">Submit</button>
    </form>
</body>
</html>
"""

RESULT_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Result</title>
</head>
<body>
    <h2>Your Score</h2>

    {% for r in results %}
        <p>{{ r }}</p>
    {% endfor %}

    <h3>Score: {{ score }} / {{ total }}</h3>

    <a href="/">Try Again</a>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, questions=QUESTIONS.keys())

@app.route("/submit", methods=["POST"])
def submit():
    score = 0
    results = []

    for i, (q, ans) in enumerate(QUESTIONS.items(), start=1):
        user = request.form.get(f"q{i}", "").strip()

        if user.lower() == ans.lower():
            score += 1
            results.append(f"{i}. Correct ✅")
        else:
            results.append(f"{i}. Wrong ❌ (Correct: {ans})")

    return render_template_string(
        RESULT_TEMPLATE,
        results=results,
        score=score,
        total=len(QUESTIONS)
    )

if name == "main":
    app.run()