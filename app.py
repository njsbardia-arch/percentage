from flask import Flask, render_template

app = Flask(__name__)

# صفحه اصلی انگلیسی
@app.route("/")
def home():
    return render_template("En.html")


# صفحه انگلیسی
@app.route("/En")
def english():
    return render_template("En.html")


# صفحه فارسی
@app.route("/Fa")
def persian():
    return render_template("Fa.html")

if __name__ == "__main__":
    app.run(debug=True)
