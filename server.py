"""Flask application for emotion detection."""

from flask import Flask, render_template, request, jsonify
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/emotionDetector")
def sent_analyzer():
    """Analyze the emotion of the provided text."""

    text_to_analyze = request.args.get('textToAnalyze')

    if not text_to_analyze:
        return jsonify({"error": "Please provide some text to analyze"}), 400

    response = emotion_detector(text_to_analyze)

    if response is None or response['dominant_emotion'] is None:
        return jsonify({"error": "Emotion detection service is unavailable"}), 500

    return jsonify(response), 200


@app.route("/")
def render_index_page():
    """Render the main application page."""

    return render_template('index.html')


if __name__ == "__main__":
    app.run(debug=True)
    