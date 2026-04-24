from flask import Blueprint, request, jsonify
from .db import get_connection

api_bp = Blueprint("api", __name__)

# ---------------- USERS ----------------
@api_bp.route("/users", methods=["GET"])
def get_users():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, email, created_at FROM users;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)

@api_bp.route("/users", methods=["POST"])
def create_user():
    data = request.json
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (name, email, password) VALUES (%s, %s, %s) RETURNING id;",
        (data["name"], data["email"], data["password"])
    )
    user_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"id": user_id}), 201

# ---------------- STEPS ----------------
@api_bp.route("/steps/<int:user_id>", methods=["GET"])
def get_steps(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT date, steps, distance, calories FROM steps WHERE user_id=%s;", (user_id,))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)

@api_bp.route("/steps/<int:user_id>", methods=["POST"])
def add_steps(user_id):
    data = request.json
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO steps (user_id, date, steps, distance, calories) VALUES (%s, %s, %s, %s, %s) RETURNING id;",
        (user_id, data["date"], data["steps"], data["distance"], data["calories"])
    )
    step_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"id": step_id}), 201

# ---------------- GOALS ----------------
@api_bp.route("/goals/<int:user_id>", methods=["GET"])
def get_goal(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT daily_steps_goal FROM goals WHERE user_id=%s;", (user_id,))
    goal = cur.fetchone()
    cur.close()
    conn.close()
    return jsonify({"daily_steps_goal": goal[0] if goal else None})

@api_bp.route("/goals/<int:user_id>", methods=["POST"])
def set_goal(user_id):
    data = request.json
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO goals (user_id, daily_steps_goal)
        VALUES (%s, %s)
        ON CONFLICT (user_id) DO UPDATE SET daily_steps_goal = EXCLUDED.daily_steps_goal;
        """,
        (user_id, data["daily_steps_goal"])
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Meta definida com sucesso"})

# ---------------- STREAKS ----------------
@api_bp.route("/streaks/<int:user_id>", methods=["GET"])
def get_streak(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT current_streak, best_streak FROM streaks WHERE user_id=%s;", (user_id,))
    streak = cur.fetchone()
    cur.close()
    conn.close()
    return jsonify({"current_streak": streak[0], "best_streak": streak[1]}) if streak else jsonify({})

@api_bp.route("/streaks/<int:user_id>", methods=["POST"])
def update_streak(user_id):
    data = request.json
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE streaks SET current_streak=%s, best_streak=%s WHERE user_id=%s;",
        (data["current_streak"], data["best_streak"], user_id)
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Streak atualizado com sucesso"})
