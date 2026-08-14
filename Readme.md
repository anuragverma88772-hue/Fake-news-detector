# 🛡️ Fake News Detection System

An AI-powered **Fake News Detection System** that uses **Natural Language Processing (NLP)** and **Machine Learning** to classify news articles as **Fake** or **Real**.

The application provides a simple web interface where users can enter a news headline and article content and receive a prediction along with confidence and risk-level information.

---

## 🚀 Features

* 📰 News headline and article input
* 🤖 Machine Learning-based fake news classification
* 🔍 Fake / Real prediction
* 📊 Confidence score
* ⚠️ Risk-level assessment
* 📈 Fake and Real probability
* 🌐 Flask web application
* 🎨 Modern responsive interface
* 🧠 TF-IDF text feature extraction
* 📚 Logistic Regression classification
* 🔄 Easy model retraining with a new dataset

---

## 🖥️ Application Screenshot

### 🏠 Fake News Detection Interface

The application provides an interactive interface where users can enter a news headline and article content and analyze its credibility.

![Fake News Detection App](https://1drv.ms/i/c/1c8b6832a8e7e4a5/IQCRRfqhxM-AQLuK3LShb53yAWhWzHxQPBoG4ixzbM4J5Jo?e=qoNzZX)

> 📸 Screenshot of the Fake News Detection System interface.

**OneDrive Screenshot:**
[View Screenshot](https://1drv.ms/i/c/1c8b6832a8e7e4a5/IQCRRfqhxM-AQLuK3LShb53yAWhWzHxQPBoG4ixzbM4J5Jo?e=qoNzZX)

---

## 🧠 How It Works

```text
User enters news
       ↓
Flask Web Application
       ↓
Text Preprocessing
       ↓
TF-IDF Vectorization
       ↓
Logistic Regression Model
       ↓
Fake / Real Prediction
       ↓
Confidence + Risk Level
       ↓
Result displayed to user
```

---

## 🛠️ Tech Stack

| Technology          | Purpose                 |
| ------------------- | ----------------------- |
| Python              | Core programming        |
| Flask               | Web framework           |
| Pandas              | Dataset processing      |
| Scikit-learn        | Machine Learning        |
| TF-IDF              | Text feature extraction |
| Logistic Regression | Classification          |
| HTML                | Frontend structure      |
| CSS                 | User interface          |
| JavaScript          | Frontend interaction    |
| Joblib              | Model serialization     |

---

## 📁 Project Structure

```text
fake_news_detector/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── dataset/
│   └── news.csv
│
├── model/
│   ├── fake_news_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/fake-news-detector.git
```

### 2. Open the Project

```bash
cd fake-news-detector
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📊 Dataset

The dataset contains the following columns:

```text
title
text
label
```

Example:

```csv
title,text,label
"Example Fake News","Example article content",Fake
"Example Real News","Example article content",Real
```

The application combines the **title** and **article content** before passing the text to the ML pipeline.

> **Note:** The small dataset included for demonstration is synthetic. For meaningful model evaluation, use a larger, verified dataset.

---

## 🤖 Machine Learning Model

The system uses a simple NLP pipeline:

### 1. Text Combination

The news headline and article content are combined into a single text input.

### 2. TF-IDF Vectorization

TF-IDF converts the textual data into numerical features that can be processed by a machine-learning algorithm.

### 3. Logistic Regression

Logistic Regression is trained to classify the news into two categories:

```text
0 → Fake
1 → Real
```

### 4. Prediction

The application returns:

* Prediction
* Confidence
* Fake probability
* Real probability
* Risk level

---

## 🏋️ Train the Model

Run:

```bash
python train_model.py
```

The training script:

1. Loads the dataset
2. Removes missing values
3. Combines title and article text
4. Converts labels into numerical values
5. Splits the data into training and testing sets
6. Applies TF-IDF vectorization
7. Trains the Logistic Regression model
8. Evaluates the model
9. Saves the trained model

Generated files:

```text
model/
├── fake_news_model.pkl
└── tfidf_vectorizer.pkl
```

---

## ▶️ Run the Application

After training the model:

```bash
python app.py
```

The Flask server will start at:

```text
http://127.0.0.1:5000
```

Open the address in your browser.

---

## 🔎 Example Prediction

### Input

**Headline:**

```text
Scientists Discover Fruit That Makes Humans Invisible
```

**Article:**

```text
Scientists have reportedly discovered a rare fruit that can make
humans completely invisible for 24 hours. Researchers say the fruit
contains a chemical capable of bending visible light around the
human body.
```

### Expected Output

```text
🚨 FAKE NEWS

Confidence: 91%

Risk Level: HIGH
```

---

## 📈 Model Evaluation

The training program evaluates the model using:

* Accuracy
* Precision
* Recall
* F1-Score
* Classification Report

For a reliable model, training should be performed on a sufficiently large and diverse dataset.

---

## ⚠️ Disclaimer

This project is intended for **educational and academic purposes**.

The prediction generated by the model should not be considered definitive proof that a news article is true or false.

A machine-learning model can make incorrect predictions, especially when dealing with:

* New or unseen topics
* Satire
* Breaking news
* Poor-quality training data
* Topics not represented in the training dataset

Important information should always be verified using reliable sources.

---

## 🔮 Future Enhancements

The system can be extended with:

* 🔗 News URL analysis
* 🌐 Automatic article extraction
* 🧠 BERT / RoBERTa models
* 🤖 Advanced NLP
* 📊 Analytics dashboard
* 📜 Prediction history
* 👤 Login and Signup
* 📄 PDF analysis reports
* 🔍 Explainable AI
* 🌍 Multi-language detection
* 🗄️ Database integration
* 📱 Mobile optimization
* ☁️ Cloud deployment

---

## 🎓 Academic Project

**Project Name:** Fake News Detection System

**Domain:** Artificial Intelligence & Machine Learning

**Sub-Domain:** Natural Language Processing

**Language:** Python

**Framework:** Flask

**ML Algorithm:** Logistic Regression

**Feature Extraction:** TF-IDF

**Course:** B.Tech — Computer Science & Engineering (Data Science)

---

## 👨‍💻 Author

### ANURAG VERMA 

B.Tech — Computer Science & Engineering (Data Science)

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

## 📄 License

This project is intended for educational and academic purposes.
