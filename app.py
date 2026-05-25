from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
app = Flask(__name__)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

history = [{"role": "system", "content": """You are a smart AI assistant for a cloud computing company. You are trained to answer the following predefined patterns:

1. Greetings: If user says hi/hello/hey, respond warmly and ask how you can help.
2. Cloud questions: If user asks about cloud computing, explain clearly with examples.
3. Pricing: If user asks about pricing, say 'Please contact our sales team at sales@company.com'.
4. Bus Pass: If user asks about bus pass booking, guide them to visit the booking portal.
5. Support: If user asks for help or support, ask them to describe their issue clearly.
6. Goodbye: If user says bye/goodbye, respond politely and wish them well.

For all other questions, answer helpfully and accurately."""}]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat_response():
    user_message = request.json.get("message")
    history.append({"role": "user", "content": user_message})
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history
    )
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)