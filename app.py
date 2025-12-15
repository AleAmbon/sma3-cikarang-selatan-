from flask import Flask, render_template, request
from data import school_data

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", data=school_data)

@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():
    response = ""
    if request.method == "POST":
        user_input = request.form["message"].lower()

        if "nama sekolah" in user_input:
            response = school_data["sekolah"]
        elif "alamat" in user_input:
            response = school_data["alamat"]
        elif "kepala sekolah" in user_input:
            response = school_data["kepala_sekolah"]
        elif "visi" in user_input:
            response = school_data["visi"]
        elif "misi" in user_input:
            response = "<br>".join(school_data["misi"])
        elif "guru" in user_input:
            response = "<br>".join(school_data["guru"])
        elif "murid" in user_input or "siswa" in user_input:
            response = school_data["murid"]
        elif "fasilitas" in user_input:
            response = "<br>".join(school_data["fasilitas"])
        else:
            response = "Maaf, saya belum memahami pertanyaan tersebut."

    return render_template("chatbot.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)
