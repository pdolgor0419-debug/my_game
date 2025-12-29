from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "secret"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/guess", methods=["GET", "POST"])
def guess():
    if "number" not in session:
        session["number"] = random.randint(1, 50)
    message = ""
    if request.method == "POST":
        guess_num = int(request.form["number"])
        if guess_num < session["number"]:
            message = "🚀 Том тоо оролдоод үз!"
        elif guess_num > session["number"]:
            message = "🧊 Жаахан бага тоо байна!"
        else:
            message = "🎉 АМЖИЛТТАЙ ТААЛАА!"
            session.pop("number")
    return render_template("guess.html", message=message)

@app.route("/rps", methods=["GET", "POST"])
def rps():
    result = ""
    choices = ["Хайч", "Чулуу", "Даавуу"]
    if request.method == "POST":
        user = request.form["choice"]
        computer = random.choice(choices)
        if user == computer:
            result = "⚖️ Тэнцлээ — " + computer
        elif (user == "Чулуу" and computer == "Хайч") or \
             (user == "Хайч" and computer == "Даавуу") or \
             (user == "Даавуу" and computer == "Чулуу"):
            result = "🏆 Чи хожлоо — " + computer
        else:
            result = "😢 Компьютер хожлоо — " + computer
    return render_template("rps.html", result=result)

@app.route("/image", methods=["GET", "POST"])
def image():
    objects = {"cat":"Муур", "car":"Машин", "tree":"Мод"}
    img, message = random.choice(list(objects.items())), ""
    if request.method == "POST":
        answer = request.form["answer"]
        correct = request.form["correct"]
        if answer == correct:
            message = "🎉 Зөв!"
        else:
            message = "❌ Буруу!"
    return render_template("image.html", img=img[0], correct=img[1], message=message)

@app.route("/fibonacci", methods=["GET", "POST"])
def fibonacci():
    a, b = random.randint(1,10), random.randint(1,10)
    next_num = a + b
    message = ""
    if request.method == "POST":
        ans = int(request.form["answer"])
        if ans == next_num:
            message = "🎉 Зөв!"
        else:
            message = f"❌ Буруу! Зөв хариу бол {next_num}"
    return render_template("fibonacci.html", a=a, b=b, message=message)

@app.route("/maze")
def maze():
    return render_template("maze.html")

if __name__ == "__main__":
    app.run(debug=True)