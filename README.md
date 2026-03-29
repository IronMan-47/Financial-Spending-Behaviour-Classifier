# The Financial Spending Behaviour Classifier

1. Student Details:
   
- Name: Adit Prasad
- Course: B.Tech Computer Science and Engineering
- University: VIT Bhopal
---

2. Overview of the project:

In this project, the category of financial behaviour of a person is predicted on the basis of financial and lifestyle contributions of the individual.

The model takes into account the user's data and returns the Financial Spending Behaviour:

- Saver
- Balanced
- Spender
- OverSpender
---

3. Objective of the project:
   
In this project, learning the concept of using machine learning to analyse the trends of the financial behaviours and classify the spending behaviours is to be undertaken.

It also demonstrates considerable notion of ML:

- The impacts of data leaking on how model works.
- The difference between accurate high-quality models and realism.

---

4. Models Used in the project: 

i) Model 1 (High Accuracy Model)

- Utilizes direct financial characteristics such as income, expenses and savings.
- Accuracy of model: ~98%
- Weakness of the model: Could overfit because of data leakage due to direct income , expense and  saving data.

---

ii) Model 2 (Realistic Model)

- Indirect features such as ratios, loan details and credit score are used.
- Accuracy of the model: ~51%
- More realistic and generalized.

---

5. Requirements of the project: 

- Python 3.8 or above

---

6. Project Instructions to install the project: 

a) Clone the Repository

```bash
git clone https:github.com/IronMan-47/Financial-Spending-Behaviour-Classifier-
cd Financial-Spending-Behaviour-Classifier-
```

---

b) Install Dependencies

```bash
pip install pandas scikit-learn
```

---

7. Configuration: 

Make sure the file Data.csv is in the same folder as your current working directory.

- main.py
- model1.py
- model2.py

The program will crash in case the file of the dataset is deleted or moved to another place.
---

8. How to Run my project: 

Project can be run on the command line:

```bash
python main.py
```

The project is command driven and does not need any graphical interface.

---

9. Input data you will Be asked: 

You will be asked to enter:

- Age
- Gender
- Education level
- Employment status
- Income, Expenses, Savings
- Loan details (if applicable)
- Credit score

---

10. Sample Test cases:
    
You can use these examples to see how it works.

The things we want to try out on the model are listed below:

a) Test Case 1 — Saver

```
Age: 25
Gender: 0
Education: 1
Employment: 1
Income: 6000
Expenses: 2000
Savings: 3000
Loan: 0
Credit Score: 780
```

Expected Output:

- Model 1 → Saver
- Model 2 → Saver / Balanced

---

b) Test Case 2 — Balanced

```
Age: 30
Gender: 1
Education: 2
Employment: 1
Income: 5000
Expenses: 3000
Savings: 1200
Loan: 1
Loan Type: 3
Loan Amount: 10000
Loan Term: 36
EMI: 400
Interest: 10
Credit Score: 700
```

Expected Output:

- Model 1 → Balanced
- Model 2 → Balanced

---

c) Test Case 3 — Spender

```
Age: 28
Gender: 0
Education: 1
Employment: 1
Income: 3500
Expenses: 3000
Savings: 300
Loan: 1
Loan Type: 2
Loan Amount: 15000
Loan Term: 36
EMI: 700
Interest: 14
Credit Score: 650
```

Expected Output:

- Model 1 → Spender
- Model 2 → Balanced / Spender

---

d) Test Case 4 — OverSpender

```
Age: 35
Gender: 1
Education: 0
Employment: 3
Income: 2000
Expenses: 2500
Savings: 100
Loan: 1
Loan Type: 2
Loan Amount: 30000
Loan Term: 60
EMI: 1500
Interest: 18
Credit Score: 550
```

Expected Output:

- Model 1 → OverSpender
- Model 2 → Spender / OverSpender

---

11. Key Learnings: 

- Importance of choice of traits.
- Impact of data leakage
- Ideal and realistic difference of ML models
- Construction of the Skeleton of  ML pipeline Construction (CLI Interaction).
---

12. Limitations of my project: 

The usage of direct features(like income , expense and saving ) may lead to poor generalisability of the model of 1.
The accuracy of model 2 is lower because strong features are removed.

---

13. Future Improvement to be made: 

The following are future Improvements that can be made.

- Pick more state-of-the-art models such as Random Forest or XGBoost.
- Enhance feature engineering.
- Use real-world datasets

---

14. Note: 

This project was made to help us learn about machine learning models and how they work with different kinds of input features and ways of getting data ready. We wanted to see how these models behave in different situations.

---
