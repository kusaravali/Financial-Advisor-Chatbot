import re

def extract_numbers(text):
    numbers = list(map(int, re.findall(r'\d+', text)))

    if len(numbers) >= 2:
        income = numbers[0]
        expenses = numbers[1]
        savings = income - expenses
        return income, expenses, savings

    return None
