# My Machine Learning & Data Science Journey

## Notice: I was facing some issue with this repo, so I had to delete and recreate it

This repository documents my learning path in machine learning and data science — from the basics of pandas and data manipulation, all the way to building and deploying image classifiers. Still learning and improving every day.

---

## Repository Structure

### Learning Materials
These are notebooks and exercises I completed while studying ML and data science fundamentals. They follow my learning path step by step.

| Folder | What I Learned |
|---|---|
| `Intro to pandas` | pandas basics — DataFrames, Series, indexing |
| `04.Filtering Data` | Filtering and querying datasets |
| `05.Data Extraction` | Extracting and loading data from different sources |
| `06.Pivot Table` | Summarizing data with pivot tables |
| `08.GroupBy and Aggregate Function` | Grouping data and applying aggregate functions |
| `09.Merging and Concatenating DataFrames` | Combining datasets |
| `11.Project 3 - Data Cleaning` | Handling missing values, outliers, and messy data |
| `12.Machine Learning` | Core ML concepts — supervised learning, model evaluation |
| `13.Project 4 - Text Classification` | Introduction to NLP and text classification |
| `Project 1` | Early practice project |
| `Project 2 - Data Visualization` | Visualizing data with Matplotlib and Seaborn |

---

### My Projects (`my_projects/`)
These are projects I built independently after going through the learning materials above. They are not perfect, but they represent what I was able to apply on my own after studying.

#### Image Classification

| Project | Description | Model | Accuracy |
|---|---|---|---|
| [Multi-Label Image Classifier](./my_projects/multi_label_img_classifier) | Classifies images into 6 scene categories: buildings, forest, glacier, mountain, sea, street | ResNet50V2 (Transfer Learning) | 90% |
| [Sad/Happy Emotion Classifier](./my_projects/sad_happy_img_classifier) | Detects emotion from facial images | MobileNetV2 (Transfer Learning) | 84% |
| [Cats & Dogs Classifier](./my_projects/cats_dogs_img_classifier) | Binary image classifier | CNN | - |

#### Text Classification

| Project | Description |
|---|---|
| [Fake News Detector](./my_projects/fake_news.ipynb) | Classifies news articles as real or fake using NLP |
| [Spam Email Classifier](./my_projects/spam_email_classifier.ipynb) | Detects spam emails |

#### Chatbot

| Project | Description |
|---|---|
| [Chatbot](./my_projects/chat_bot.ipynb) | A simple conversational chatbot built with deep learning |

#### Regression & Recommendation

| Project | Description |
|---|---|
| [House Price Prediction](./my_projects/house_prediction.ipynb) | Predicts house prices based on property features |
| [Movie Recommendation](./my_projects/movie_recommendation.ipynb) | Recommends movies based on user preferences |

---

## Tech Stack

- **Language:** Python
- **Deep Learning:** TensorFlow, Keras
- **Machine Learning:** Scikit-learn
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Environment:** Google Colab

---

## How to Run

All notebooks are built in Google Colab. To run any of them:

1. Open the `.ipynb` file on GitHub
2. Click **Open in Colab** at the top
3. Connect your Google Drive if the project needs a dataset
4. Run all cells: **Runtime → Run All**

---

## About

I started learning data science and machine learning from scratch. This repo is an honest record of that journey — the structured learning exercises and the projects I tried to build on my own afterward. Still a work in progress, and I am always looking to improve.
