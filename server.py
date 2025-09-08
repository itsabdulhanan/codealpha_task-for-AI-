from flask import Flask, request, jsonify, render_template
import google.generativeai as genai

# Flask app setup
app = Flask(__name__, template_folder="templates", static_folder="static")

# 🔑 Gemini API key (tumhari wali)
genai.configure(api_key=" AIzaSyCQ3U2L2AqEeARDYRwfl2NyATb8MBxO8P4  ")

# ✅ Correct model (fast & best for chatbot)
model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/")
def home():
    """Serve the main chatbot page"""
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    """Handle user messages and return AI response"""
    try:
        data = request.get_json()
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "No message provided"}), 400

        # Generate AI response
        response = model.generate_content(user_message)

        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("🚀 Chatbot server is running at http://127.0.0.1:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)
