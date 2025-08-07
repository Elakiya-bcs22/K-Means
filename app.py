from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model and scaler
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        listening_hours = float(request.form['listening_hours'])
        genre_count = float(request.form['genre_count'])
        playlist_count = float(request.form['playlist_count'])

        data = np.array([[listening_hours, genre_count, playlist_count]])
        data_scaled = scaler.transform(data)

        cluster = model.predict(data_scaled)[0]

        return render_template('index.html', prediction=f"Predicted Cluster: {cluster}")
    except Exception as e:
        return render_template('index.html', prediction=f"Error: {e}")

if __name__ == '__main__':
    app.run(debug=True)
