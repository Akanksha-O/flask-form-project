from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)
#mongodb atlas connection
client = MongoClient("mongodb+srv://akankshaojhainfo_db_user:onuIZ2BzLw5lMIE5@cluster0.fj5y0vb.mongodb.net/?appName=Cluster0")
db = client["formDB"]
collection = db["users"]

@app.route("/", methods=["GET","POST"])
def form():
    error_message=None

    if request.method == "POST":
        name=request.form.get("name")
        email=request.form.get("email")

        try:
            #insert data into mongodb
            collection.insert_one({"name": name, "email":email})
            return redirect(url_for("success"))
        except Exception as e:
            error_message=str(e)

    return render_template("form.html", error=error_message)
@app.route("/success")
def success():
    return "Form submitted successfully!"
if __name__=="__main__":
    app.run(debug=True)


