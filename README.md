# 📈 AI-Powered Stock Movement Predictor

This project is a web application that predicts the next day's stock price movement (**Up or Down**) for a given ticker. It leverages a machine learning model enriched with sentiment analysis from financial news headlines, combining **quantitative** and **qualitative** data for more accurate predictions.

---

## 🚀 Features

* **Technical Analysis**: Utilizes historical stock data to calculate indicators like daily returns and moving averages.
* **Sentiment Analysis**: Converts financial news headlines into embeddings using a `SentenceTransformer` model.
* **Machine Learning Model**: Trains a `RandomForestClassifier` on technical + sentiment features.
* **Interactive Web UI**: A user-friendly **Streamlit** app for real-time predictions and visualizations.
* **Secure API Key Handling**: Uses a `.env` file to safely manage the NewsAPI key.

---

## 🛠 Tech Stack

* **Programming Language**: Python 3
* **Data Manipulation**: pandas
* **Data Sources**: yfinance, NewsAPI
* **Machine Learning**: scikit-learn
* **NLP / Embeddings**: sentence-transformers
* **Web Framework**: Streamlit
* **Environment Management**: python-dotenv

---

## 🏗 Project Architecture

The application follows a simple yet powerful pipeline:

1. **Data Collection** → Fetch stock data & financial news headlines from APIs.
2. **Feature Engineering** → Calculate technical indicators & transform news into embeddings.
3. **Model Training** → Train a `Random Forest` model & save it via `joblib`.
4. **Inference (Web App)** → Streamlit loads the model, processes live data, and serves predictions.

---

## ⚙️ Setup and Usage

### 1. Prerequisites

* Python **3.8+**
* A free API key from [newsapi.org](https://newsapi.org)

### 2. Installation

```bash
# Clone the repository
git clone <your-repository-url>
cd <repository-name>

# Create and activate a virtual environment
python -m venv venv

# Windows
env\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the project root and add your API key:

```env
NEWS_API_KEY="YOUR_ACTUAL_API_KEY_GOES_HERE"
```

### 4. Running the Application

#### Stage 1: Collect Data

```bash
python collect_data.py
```

This generates CSV files (e.g., `AAPL_stock_data.csv`, `AAPL_news_headlines.csv`).

#### Stage 2: Train the Model

```bash
python train_model.py
```

This trains the ML model and saves it as `stock_predictor_model.joblib`.

#### Stage 3: Launch the Web App

```bash
streamlit run app.py
```

Your browser will open the Streamlit application.

---

## 📂 File Structure

```
.
├── 📂 venv/                        # Virtual environment
├── 📄 .env                         # API key config
├── 📄 .gitignore                   # Git ignore rules
├── 📜 app.py                       # Streamlit web app
├── 📜 collect_data.py              # Data collection script
├── 📜 train_model.py               # Model training script
├── 📄 requirements.txt             # Dependencies
├── 🤖 stock_predictor_model.joblib # Trained ML model
├── 📄 README.md                    # Documentation (this file)
└── 📈 *.csv                        # Generated stock/news data
```

---

## 📊 Example Workflow

1. Fetch Apple stock & news data → `collect_data.py`
2. Train the model → `train_model.py`
3. Run web app → `app.py`
4. Enter ticker (e.g., **AAPL**) → Get next-day prediction (**Up/Down**)

---

## 💡 Future Improvements

* Add deep learning models (e.g., LSTMs, Transformers)
* Include alternative news sources (Twitter, Reddit)
* Deploy via Docker / cloud for production

---

## 📜 License

This project is licensed under the MIT License.
