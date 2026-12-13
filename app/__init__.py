from flask import Flask, jsonify, render_template, request


def create_app():
    app = Flask(__name__)
    tasks = []

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/api/tasks")
    def list_tasks():
        return jsonify(tasks)

    @app.post("/api/tasks")
    def add_task():
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()

        if not title:
            return jsonify(error="title is required"), 400

        task = {"id": len(tasks) + 1, "title": title}
        tasks.append(task)

        return jsonify(task), 201

    return app