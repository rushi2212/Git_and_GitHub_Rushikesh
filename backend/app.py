from flask import Flask, render_template, request, redirect, url_for, jsonify

from pymongo import MongoClient
from dotenv import load_dotenv

import os
import json

load_dotenv()

app = Flask(
    __name__,
    template_folder="../frontend/templates"
)



client = MongoClient(os.getenv("MONGO_URI"))

db = client["flask_assignment"]
users = db["users"]


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/api")
def api():

    try:
        with open("data.json", "r") as file:
            data = json.load(file)

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500



@app.route("/submit", methods=["POST"])
def submit():

    try:
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        if not name or not email or not message:
            return render_template(
                "index.html",
                error="Please fill all the fields.",
                name=name,
                email=email,
                message=message
            )


        data = {
            "name": name,
            "email": email,
            "message": message
        }

        users.insert_one(data)

        return redirect(url_for("success"))

    except Exception as e:
        return render_template(
            "index.html",
            error=str(e)
        )


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)