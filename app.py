from flask import Flask, render_template, request

app = Flask(__name__)

site_title = "My Python site"

posts = ["Welcome post", "Learning Flask", "Deploying Site"]

author = {
    "name": "Sanjay",
    "email": "sanjay@email.com"
}

def is_popular(views):
    return views > 50

@app.route("/")
def home():
    views = 100
    popular = is_popular(views)
    return render_template("home.html", title=site_title, posts=posts, views=views, popular=popular)

@app.route("/about")
def about():
    return render_template("about.html", author=author)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        return f"Thank you, {name}, for your message!"
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
