import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def classify(row):
    if row["expense_ratio"] >= 1 or row["debt_to_income_ratio"] > 0.5:
        return "OverSpender" 
    elif row["expense_ratio"] > 0.75:
        return "Spender"   
    elif row["expense_ratio"] >= 0.5:
        return "Balanced"  
    else:
        return "Saver" 
def prediction(model, l):
    return model.predict(l)
df=pd.read_csv("Data.csv")

df=df.drop(columns=["user_id","record_date","job_title","region"])

df["expense_ratio"] = df["monthly_expenses_usd"] / df["monthly_income_usd"]
df["savings_ratio"] = df["savings_usd"] / df["monthly_income_usd"]
df["Financial_Behavior"] = df.apply(classify, axis=1)
df=df.drop(columns=["expense_ratio","savings_ratio","monthly_income_usd","monthly_expenses_usd","savings_usd","debt_to_income_ratio"])

df["gender"]=df["gender"].map({"Male":0,"Female":1,"Other":2})
df["education_level"]=df["education_level"].map({"High School":0,"Bachelor":1,"Master":2,"PhD":3,"Other":4})
df["employment_status"]=df["employment_status"].map({"Self-employed":0,"Employed":1,"Student":2,"Unemployed":3})
df["has_loan"]=df["has_loan"].map({"Yes":1,"No":0})
df["loan_type"] = df["loan_type"].fillna("No Loan")
df["loan_type"]=df["loan_type"].map({"No Loan":0,"Education":1,"Business":2,"Car":3,"Home":4})
df["Financial_Behavior"]=df["Financial_Behavior"].map({"Saver":0,"Balanced":1,"Spender":2,"OverSpender":3})

X=df.drop(columns="Financial_Behavior")
Y=df["Financial_Behavior"]

X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)

model=DecisionTreeClassifier()
model.fit(X_train,Y_train)

Y_predict=model.predict(X_test)

accuracy=accuracy_score(Y_test,Y_predict)
