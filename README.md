# Labb 3 – Linjär klassificering

**Ann Mathenge**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Gremlet/Labb3-Ann-Mathenge/blob/main/report.ipynb)

## 📖 About

This lab explores **linear classification** using a simple boundary line  
\(y = −x + 0.2\) to separate two clusters of points.  
The project demonstrates how different slopes and intercepts affect how data is divided.

## 🧠 Files

- **`lab3.py`** – Main program.  
  Reads `unlabelled_data.csv`, classifies each point as 0 or 1 using \(y = −x + 0.2\),  
  saves the results to `labelled_data.csv`, and plots the data with the decision boundary.
- **`data/labelled_data.csv`** – Output file containing the labelled points.
- **`report.ipynb`** – VG section. Compares my line with  
  \(f(x)=−0.489x\), \(g(x)=−2x+0.16\), \(h(x)=800x−120\), and \(y=x\),  
  discusses how each divides the data.
- **`data/unlabelled_data.csv`** – Input data.

## ▶️ How to run

```bash
python lab3.py
```
