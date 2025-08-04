from flask import Flask , render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    marks=[
        {"name": "Alice", "marks": 85},
        {"name": "Bob", "marks": 90},
        {"name": "Charlie", "marks": 78},
        {"name": "David", "marks": 92},           
    ]
    return render_template("index.html", marks=marks)

app.run(debug=True)