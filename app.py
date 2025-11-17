from flask import Flask, request, url_for, render_template, session, redirect
from dbhelper import *

app = Flask(__name__)
app.secret_key = "cedyy"

@app.route("/")
def home():
    return render_template("index.html")
    
@app.route("/positions")
def positions_page():
    positions = get_all_positions()
    return render_template("positions.html", positions=positions)
    
@app.route("/positions/add", methods=["POST"])
def add_positions_page():
    id = request.form["posID"]
    name = request.form["posName"]
    num = request.form["numOfPositions"]
    stat = request.form["posStat"]
    add_position(id, name, num, stat)
    return redirect("/positions")

@app.route("/positions/update/<int:posID>", methods=["POST"])
def update_positions_page(posID):
    name = request.form["posName"]
    num = request.form["numOfPositions"]
    stat = request.form["posStat"]
    update_positions(posID, name, num, stat)
    return redirect("/positions")
    
@app.route("/positions/delete/<int:posID>")
def delete_positions_page(posID):
    delete_positions(posID)
    return redirect("/positions")
    
@app.route("/voters")
def voters_page():
    voters = get_all_voters()
    return render_template("voters.html", voters=voters)
    
@app.route("/voters/add", methods=["POST"])
def add_voters_page():
    id = request.form["voterID"]
    pas = request.form["voterPass"]
    fname = request.form["voterFname"]
    mname = request.form["voterMname"]
    lname = request.form["voterLname"]
    stats = request.form["voterStats"]
    voted = request.form["voted"]
    add_voters(id, pas, fname, mname, lname, stats, voted)
    return redirect("/voters")
    
@app.route("/voters/update/<int:voterID>", methods=["POST"])
def update_voters_page(voterID):
    pas = request.form["voterPass"]
    fname = request.form["voterFname"]
    mname = request.form["voterMname"]
    lname = request.form["voterLname"]
    stats = request.form["voterStats"]
    voted = request.form["voted"]
    update_voters(voterID, pas, fname, mname, lname, stats, voted)
    return redirect("/voters")
    
@app.route("/voters/delete/<int:voterID>")
def delete_voters_page(voterID):
    delete_voters(voterID)
    return redirect("/voters")

if __name__=="__main__":
    app.run(debug=True)