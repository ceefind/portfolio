from flask import *


app = Flask(__name__)

@app.route("/")
def cv():
    return render_template("portfolio.html")


if __name__== "__main__":
    app.run(debug=True)
