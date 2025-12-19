from flask import Flask, request, jsonify
from flask_cors import CORS

from rag import retrieve_context
from llm import generate_answer

app = Flask(__name__)
CORS(app)

# ===============================
# Health Check
# ===============================
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "Career GenAI Chatbot (Unlimited RAG + LLM)",
        "message": "Backend is running successfully"
    })


# ===============================
# Chat Endpoint
# ===============================
@app.route("/chat", methods=["POST"])
def chat():
    try:
        # ---- Parse request safely ----
        data = request.get_json(force=True)
        user_query = data.get("message", "").strip()

        if not user_query:
            return jsonify({
                "answer": "Please ask a career-related question."
            })

        print(f"[USER QUERY] {user_query}")

        # ---- Step 1: Retrieve RAG context ----
        context = retrieve_context(user_query)

        if not context or len(context.strip()) == 0:
            context = "No specific career data found."

        print("[RAG CONTEXT RETRIEVED]")

        # ---- Step 2: Build prompt for LLM ----
        prompt = f"""
You are an expert career guidance AI.

Use the career information below to answer the user's question accurately.
If exact information is not available, give general professional guidance.

Career Knowledge Base:
{context}

User Question:
{user_query}

Rules:
- Be clear and structured
- Give practical advice
- Use simple language
- Do NOT say you are an AI model

Answer:
"""

        # ---- Step 3: Generate answer using LLM (WITH FALLBACK) ----
        answer = generate_answer(prompt, fallback_context=context)

        if not answer or len(answer.strip()) == 0:
            answer = (
                "I couldn’t generate a response right now. "
                "Please try asking in a different way."
            )

        print("[LLM ANSWER GENERATED]")

        # ---- Final response ----
        return jsonify({
            "answer": answer
        })

    except Exception as e:
        print("[BACKEND ERROR]", str(e))
        return jsonify({
            "answer": "⚠️ Backend error occurred. Please try again later."
        })


# ===============================
# App Runner
# ===============================
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
