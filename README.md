# Brain Tumor Detection System

![Brain Tumor Detection App](https://github.com/user-attachments/assets/2fd58c50-a3d1-492e-8e47-937be03e20e3)

A deep learning-powered web application built with **Flask** and **TensorFlow/Keras** that uses a Convolutional Neural Network (CNN) to classify brain MRI scans into four categories:

- **Glioma**
- **Meningioma**
- **No Tumor**
- **Pituitary**

Users can upload an MRI scan for instant in-memory prediction and view the model's training accuracy and loss curves directly in the browser.

## Features

- **MRI Classification (`/predict`)**: Upload a brain MRI image and get an instant prediction without writing files to disk.
- **Training Results (`/training`)**: Interactive rendering of training and validation accuracy/loss curves from `training_history.npy`.
- **About (`/about`)**: Project overview and team/supervisor information.

## Tech Stack

- **Backend**: Python, Flask
- **Deep Learning**: TensorFlow / Keras (`best_model.h5`)
- **Image Processing & Plotting**: Pillow, NumPy, Matplotlib (`Agg` backend)
- **Frontend**: HTML & CSS (Jinja2 templates)

## Project Structure

```text
├── app.py                   # Flask app entrypoint and routes
├── predict.py               # In-memory MRI preprocessing and prediction blueprint
├── training_results.py      # Training accuracy/loss visualization blueprint
├── best_model.h5            # Pre-trained CNN model
├── training_history.npy     # Saved training history metrics
├── requirements.txt         # Python dependencies
├── .gitignore
├── templates/
│   ├── home.html
│   ├── index.html
│   ├── training.html
│   └── about.html
└── static/
    └── images/
        └── jawad.jpeg
```

## Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/<YOUR-USERNAME>/<YOUR-REPO>.git
   cd <YOUR-REPO>
   ```

2. **Create and activate a virtual environment**
   ```powershell
   python -m venv .tf_env
   .\.tf_env\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Start the app**
   ```powershell
   python app.py
   ```

5. Open `http://127.0.0.1:5000/` in your browser.

## Deploy on Vercel

1. Push this repository to GitHub.
2. Go to [vercel.com](https://vercel.com/) → **Add New → Project** and import your repo.
3. Vercel automatically detects the Flask app (`app.py`) and `requirements.txt`.
4. Under **Environment Variables**, add:
   - `VERCEL_SUPPORT_LARGE_FUNCTIONS` = `1` *(recommended for TensorFlow bundle size)*
5. Click **Deploy**.
