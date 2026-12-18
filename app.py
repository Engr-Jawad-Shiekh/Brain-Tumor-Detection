from flask import Flask, render_template
from predict import predict_app
from training_results import training_app

app = Flask(__name__)

# Register Blueprints
app.register_blueprint(predict_app, url_prefix="/predict")
app.register_blueprint(training_app, url_prefix="/training")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
