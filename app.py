from flask import Flask, request, jsonify, send_from_directory
from openai import OpenAI
import os

app = Flask(__name__)

# OpenAI API key environment variable nundi teesukuntundi
API_KEY = os.environ.get("OPENAI_API_KEY")

client = OpenAI(api_key=API_KEY) if API_KEY else None


# =========================
# HOME PAGE
# =========================
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# =========================
# GENERATE EMAIL REPLY
# =========================
@app.route("/generate", methods=["POST"])
def generate_reply():

    try:

        # API key check
        if not client:
            return jsonify({
                "success": False,
                "error": "OPENAI_API_KEY is not configured."
            }), 500

        # Frontend data
        data = request.get_json()

        email = data.get("email", "").strip()
        tone = data.get("tone", "Professional")
        length = data.get("length", "Medium")
        language = data.get("language", "English")

        # Email empty check
        if not email:
            return jsonify({
                "success": False,
                "error": "Please enter an email."
            }), 400


        # =========================
        # AI PROMPT
        # =========================

        prompt = f"""
You are an AI Email Reply Generator.

Read the email below and create an appropriate reply.

EMAIL:
{email}

REPLY TONE:
{tone}

REPLY LENGTH:
{length}

REPLY LANGUAGE:
{language}

Instructions:

1. Reply directly to the email.
2. Keep the reply natural and professional.
3. Follow the selected tone.
4. Follow the selected length.
5. Write the complete reply in the selected language.
6. Do not explain your answer.
7. Do not add unnecessary headings.
8. Do not invent information.
9. Include an appropriate greeting and closing when suitable.
"""


        # =========================
        # OPENAI REQUEST
        # =========================

        response = client.responses.create(
            model="gpt-5-mini",
            input=prompt
        )

        reply = response.output_text.strip()


        # =========================
        # SEND RESULT TO FRONTEND
        # =========================

        return jsonify({
            "success": True,
            "reply": reply
        })


    except Exception as e:

        print("ERROR:", e)

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# =========================
# TEST ROUTE
# =========================

@app.route("/test")
def test():

    return jsonify({
        "status": "Backend is running",
        "message": "AI Email Reply Generator backend is working!"
    })


# =========================
# START SERVER
# =========================

if __name__ == "__main__":

    print("")
    print("======================================")
    print("     AI EMAIL REPLY GENERATOR")
    print("======================================")
    print("")
    print("Backend running at:")
    print("http://127.0.0.1:5000")
    print("")
    print("Test backend:")
    print("http://127.0.0.1:5000/test")
    print("")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
