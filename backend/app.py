from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

from dotenv import load_dotenv
from bson import ObjectId
from datetime import datetime

import uuid
import hashlib
import os
import json

load_dotenv()

app = Flask(__name__, template_folder="../frontend/templates")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api")
def api():
    try:
        with open("data.json", "r") as file:
            return jsonify(json.load(file))
    except Exception as e:
        return jsonify({"error": str(e)}), 500



@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():


    item_name = request.form.get("itemName")
    item_description = request.form.get("itemDescription")

    if not item_name or not item_description:
        return "Item Name and Item Description are required", 400


    item_id = ObjectId()
    item_uuid = str(uuid.uuid4())


    item_hash = hashlib.sha256(
        f"{item_name}{item_description}{item_uuid}".encode()
    ).hexdigest()

    todo = {
        "_id": item_id,
        "itemName": item_name,
        "itemDescription": item_description,
        "itemUUID": item_uuid,
        "itemHash": item_hash,
        "created_at": datetime.now()
    }


    todos.insert_one(todo)
    

    return render_template("success.html", item=todo)


if __name__ == "__main__":
    app.run(debug=True)