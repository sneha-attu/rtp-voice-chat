from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start():

    local_port = request.form.get("local_port") or "5004"
    remote_host = request.form.get("remote_host") or "127.0.0.1"
    remote_port = request.form.get("remote_port") or "5005"




    return "started"


if __name__ == "__main__":
    app.run(debug=True)