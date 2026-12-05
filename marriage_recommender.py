def get_valid_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            if 10 <= age <= 100:
                return age
            print("Please enter a realistic age between 10 and 100.")
        except ValueError:
            print("Invalid input. Please enter a whole number for your age.")

def get_valid_choice(prompt, valid_options):
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_options:
            return choice
        print(f"Invalid option. Please choose from: {', '.join(valid_options)}")

def evaluate_marriage_readiness():
    print("--- Marriage Readiness Advisor ---\n")
    
    # 1. Gather validated inputs
    age = get_valid_age()
    gender = get_valid_choice("Enter your gender (male/female/other): ", ["male", "female", "other"])
    education = get_valid_choice("Highest qualification (high school/bsc/msc/phd/other): ", ["high school", "bsc", "msc", "phd", "other"])
    finances = get_valid_choice("Are you financially stable? (yes/no): ", ["yes", "no"])
    emotional = get_valid_choice("Do you feel emotionally ready for a lifelong commitment? (yes/no): ", ["yes", "no"])

    print("\n--- Recommendation ---")

    # 2. Check foundational readiness first
    if age < 21:
        print(f"At {age}, it is generally recommended to wait. Focus on personal growth, education, and career first.")
        return

    if emotional == "no":
        print("Emotional readiness is the most important factor. Take more time for yourself before getting married.")
        return

    # 3. Evaluate based on age, education, and financial stability
    higher_ed = education in ["bsc", "msc", "phd"]

    if age >= 25 and finances == "yes" and higher_ed:
        print(f"At {age} with a {education.upper()} and financial stability, you are in an ideal position for marriage.")
    elif age >= 25 and finances == "yes":
        print(f"At {age}, your financial and emotional stability make this a great time for marriage.")
    elif 21 <= age < 25 and finances == "yes":
        print(f"At {age}, you are on the younger side, but your financial stability makes marriage a workable option.")
    elif age >= 21 and finances == "no":
        print(f"At {age}, you are old enough, but waiting until you are financially stable will reduce future stress.")
    else:
        print(f"At {age}, consider taking a little more time to align your career and personal goals before settling down.")

if __name__ == "__main__":
    evaluate_marriage_readiness()
