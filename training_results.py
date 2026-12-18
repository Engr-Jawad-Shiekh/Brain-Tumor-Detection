from flask import Blueprint, render_template
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import io, base64, os

training_app = Blueprint('training_app', __name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@training_app.route("/")
def training_page():
    try:
        history = np.load(os.path.join(BASE_DIR, "training_history.npy"), allow_pickle=True).item()

        acc = history.get("accuracy", [])
        val_acc = history.get("val_accuracy", [])
        loss = history.get("loss", [])
        val_loss = history.get("val_loss", [])

        fig, ax = plt.subplots(1, 2, figsize=(10, 4))
        ax[0].plot(acc, label="Train Accuracy")
        ax[0].plot(val_acc, label="Val Accuracy")
        ax[0].set_title("Accuracy")
        ax[0].legend()

        ax[1].plot(loss, label="Train Loss")
        ax[1].plot(val_loss, label="Val Loss")
        ax[1].set_title("Loss")
        ax[1].legend()

        img = io.BytesIO()
        plt.tight_layout()
        plt.savefig(img, format='png')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        plt.close()

        return render_template("training.html", plot_url=plot_url)
    except Exception as e:
        return f"Error loading training results: {str(e)}"
