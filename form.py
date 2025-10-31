from flask import Flask,render_template,request,jsonify
form=Flask(__name__)
@form.route("/",methods=["POST","GET"])
def home_pge():
    return render_template("index.html")

@form.route("/final",methods=["POST"])
def inputs():
    if(request.method=="POST"):
        nme=request.json["name"]
        add=request.json["address"]
        passw=request.json["password"]
        age=int(request.json["age"])
        gender=request.json["gender"]
        data="name:"+nme+"\naddress:"+add+"\nage:"+str(age)+"\ngender:"+gender
        result=data
    return jsonify(result)
if __name__=="__main__":
    form.run(host="127.0.0.1",port=5003)