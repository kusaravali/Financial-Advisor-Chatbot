from utils.rules import analyze_finances
import google.generativeai as genai

def generate_advice(income, expenses, savings):
    return analyze_finances(income, expenses, savings)


def generate_advice(income, expenses,instruments,risk_tolerance):
    savings = income - expenses
    API_KEY="AIzaSyCujqW-NH4IK3LkivCY9OM2tLLeHjUZTBE"
    genai.configure(api_key=API_KEY)
    model=genai.GenerativeModel("gemini-2.5-flash")
    prompt = f"My income is {income}, my expenses are {expenses}, I have savings of {savings}. I prefer to invest in {instruments} and my risk tolerance is {risk_tolerance}. What investment advice can you give me?"
    response = model.generate_content(prompt)
    advice = response.text
    return advice
