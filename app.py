from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-secret-key"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"posts": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_next_post_id(data):
    posts = data.get("posts", [])
    if not posts:
        return 1
    return max(p["id"] for p in posts) + 1


@app.route("/")
def index():
    data = load_data()
    posts = sorted(data.get("posts", []), key=lambda p: p.get("id", 0), reverse=True)
    return render_template("index.html", posts=posts)


@app.route("/post/new", methods=["GET", "POST"])
def new_post():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "Anonimo").strip()
        content = request.form.get("content", "").strip()
        if not title or not content:
            flash("Título y contenido son obligatorios.", "error")
            return redirect(url_for("new_post"))

        data = load_data()
        post = {
            "id": get_next_post_id(data),
            "title": title,
            "author": author or "Anonimo",
            "content": content,
            "comments": []
        }
        data.setdefault("posts", []).append(post)
        save_data(data)
        flash("Publicación creada.", "success")
        return redirect(url_for("index"))

    return render_template("new_post.html")


@app.route("/post/<int:post_id>")
def view_post(post_id):
    data = load_data()
    post = next((p for p in data.get("posts", []) if p.get("id") == post_id), None)
    if post is None:
        flash("Publicación no encontrada.", "error")
        return redirect(url_for("index"))
    return render_template("post.html", post=post)


@app.route("/post/<int:post_id>/comment", methods=["POST"])
def add_comment(post_id):
    name = request.form.get("name", "Anonimo").strip()
    rating = request.form.get("rating")
    try:
        rating = int(rating) if rating else None
        if rating is not None and (rating < 1 or rating > 5):
            rating = None
    except ValueError:
        rating = None

    text = request.form.get("text", "").strip()
    if not text:
        flash("Comentario vacío.", "error")
        return redirect(url_for("view_post", post_id=post_id))

    data = load_data()
    post = next((p for p in data.get("posts", []) if p.get("id") == post_id), None)
    if post is None:
        flash("Publicación no encontrada.", "error")
        return redirect(url_for("index"))

    comment = {
        "name": name or "Anonimo",
        "rating": rating,
        "text": text
    }
    post.setdefault("comments", []).append(comment)
    save_data(data)
    flash("Comentario añadido.", "success")
    return redirect(url_for("view_post", post_id=post_id))


if __name__ == "__main__":
    app.run(debug=True)
