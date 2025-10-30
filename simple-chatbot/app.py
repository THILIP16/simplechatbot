from flask import Flask, render_template, request, jsonify, session
from chatbot import chatbot_response

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed to use sessions

@app.route("/")
def home():
    # Initialize session history
    if 'history' not in session:
        session['history'] = []
    return render_template("index.html")

@app.route("/get", methods=["GET"])
def get_bot_response():
    user_msg = request.args.get('msg')

    # Get history from session
    history = session.get('history', [])

    # Get bot response
    response = chatbot_response(user_msg, history)

    # Update session history
    history.append(user_msg)
    history.append(response)
    session['history'] = history

    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True)
