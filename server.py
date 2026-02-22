from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Koyo Profile</title>
        <style>
            body {
                font-family: Arial;
                background: linear-gradient(to right, #ffd6ec, #ffe9f5);
                text-align: center;
                padding: 50px;
            }
            h1 {
                color: #d63384;
                font-size: 40px;
            }
            p {
                font-size: 18px;
            }
            .card {
                background: white;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                display: inline-block;
                margin-top: 20px;
            }
        </style>
    </head>
    <body>
        <h1>Hi, this is Koyo, Kimberly Gwyn!</h1>
        <div class="card">
            <p><b>Faculty:</b> Computer Science</p>
            <p><b>Major:</b> Information Systems</p>
            <p><b>Academic Year:</b> 2025-2026</p>
            <p><b>Year/Semester:</b> 1st Year / 2nd Semester</p>
            <p><b>Student ID:</b> 12510568 / 105012510095</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)