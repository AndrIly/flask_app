from flask import Flask 
import os

app = Flask(__name__)

@app.route('/')
def home():
	message = os.getenv("APP_MESSAGE", "Default message")
	print("Test deploy")
	return message

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT", 5000)))
