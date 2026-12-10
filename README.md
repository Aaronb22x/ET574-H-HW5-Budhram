# ET574-H-HW5-Budhram

# Phishing Website Data Visualizer

## 1. Project Description

This project is a Python desktop application developed for ET574 Homework 5. It analyzes website phishing data and displays the distribution of legitimate, suspicious, and phishing websites through a graphical user interface.

## 2. Features

- Load a dataset through a file selection dialog.
- Process and analyze data using Pandas and NumPy.
- Display website classification counts.
- Generate a bar chart in a separate window.
- Handle invalid dataset files using exception handling.
- Organize code using object-oriented programming.

## 3. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- wxPython
- Visual Studio Code
- Git and GitHub

## 4. Installation Instructions

Install Python and clone this repository.

Open the project folder in Visual Studio Code and install the required libraries using:

`py -m pip install -r requirements.txt`

## 5. How to Run

Execute the following command in the terminal:

`py main.py`

Click Open Dataset and select PhishingData.arff.

Click Generate Bar Chart to display the website classification results in a separate window.

## 6. Dataset Information

Dataset: Website Phishing

Source: UCI Machine Learning Repository

https://archive.ics.uci.edu/dataset/379/website+phishing

The dataset contains 1,353 website records with nine input features and one classification variable.

Classification values:

- 1: Legitimate
- 0: Suspicious
- -1: Phishing

The dataset is used to visualize the distribution of website classifications.