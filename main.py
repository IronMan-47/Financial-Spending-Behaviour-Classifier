import model1
import model2

def label_map(val):
    if val == 3:
        return "OverSpender"
    elif val == 2:
        return "Spender"
    elif val == 1:
        return "Balanced"
    elif val == 0:
        return "Saver"
    else:
        return "Error"

print("\n--- Financial Behaviour Predictor ---\n")

# ----------- USER INPUT -----------

age = int(input("Enter your Age: "))

print("\nGender: Male(0), Female(1), Other(2)")
gender = int(input("Enter: "))

print("\nEducation: High School(0), Bachelor(1), Master(2), PhD(3), Other(4)")
education_level = int(input("Enter: "))

print("\nEmployment: Self-employed(0), Employed(1), Student(2), Unemployed(3)")
employment_status = int(input("Enter: "))

income = int(input("\nEnter Monthly Income (USD): "))
expenses = int(input("Enter Monthly Expenses (USD): "))
savings = int(input("Enter Savings (USD): "))

print("\nDo you have a loan? Yes(1) No(0)")
has_loan = int(input("Enter: "))

loan_type = 0
loan_amount_usd = 0
loan_term_months = 0
monthly_emi_usd = 0
loan_interest_rate_pct = 0

if has_loan == 1:
    print("\nLoan Type: Education(1), Business(2), Car(3), Home(4)")
    loan_type = int(input("Enter: "))
    loan_amount_usd = int(input("Loan Amount: "))
    loan_term_months = int(input("Loan Term (months): "))
    monthly_emi_usd = int(input("Monthly EMI: "))
    loan_interest_rate_pct = int(input("Interest Rate (%): "))

credit_score = int(input("\nEnter Credit Score: "))

# ----------- FEATURE ENGINEERING -----------

savings_ratio = savings / income if income != 0 else 0
debt_to_income_ratio = monthly_emi_usd / income if income != 0 else 0
savings_to_income_ratio = savings / income if income != 0 else 0

# ----------- MODEL INPUTS -----------

# Model 2 (12 features)
input_model2 = [[
    age, gender, education_level, employment_status,
    has_loan, loan_type, loan_amount_usd,
    loan_term_months, monthly_emi_usd,
    loan_interest_rate_pct, credit_score,
    savings_ratio
]]

# Model 1 (16 features)
input_model1 = [[
    age, gender, education_level, employment_status,
    income, expenses, savings,
    has_loan, loan_type, loan_amount_usd,
    loan_term_months, monthly_emi_usd,
    loan_interest_rate_pct,
    debt_to_income_ratio,
    credit_score,
    savings_to_income_ratio
]]

# ----------- PREDICTIONS -----------

res1 = model1.prediction(model1.model, input_model1)
res2 = model2.prediction(model2.model, input_model2)

print("\n------------- RESULTS -------------\n")

print("Model 1 (High Accuracy Model):")
print("Prediction:", label_map(res1[0]))
print("Accuracy: ~98%")
print("Note: Uses direct financial features → may overfit (data leakage)\n")

print("Model 2 (Realistic Model):")
print("Prediction:", label_map(res2[0]))
print("Accuracy: ~51%")
print("Note: Uses indirect features → more realistic but less accurate\n")

print("-----------------------------------")