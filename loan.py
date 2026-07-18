from flask import Flask, request
import pickle

#print("--- SCRIPT IS STARTING ---")

app = Flask(__name__)

with open('classifier.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/', methods=['GET'])
def hello():
    return "hello world"

@app.route('/predict', methods=['POST'])
def predict():
    loan_req = request.get_json()

    if loan_req['Gender'] == "Male":
        Gender = 0
    else:
        Gender = 1

    if loan_req['Married'] == "No":
        Married = 0
    else:
        Married = 1

    ApplicantIncome = loan_req['ApplicantIncome']
    LoanAmount = loan_req['LoanAmount']
    CreditHistory= loan_req['CreditHistory'] 

    input_data = [Gender, Married, ApplicantIncome, LoanAmount, CreditHistory]

    res = model.predict([input_data])

    if res[0] == 1:
        pred = "Approved"
    else:
        pred = "Rejected"

    return {"loan_approval_status":pred}


# Add these lines at the bottom to start the server
if __name__ == '__main__':
    app.run(debug=True)