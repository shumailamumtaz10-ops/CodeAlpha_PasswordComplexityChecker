import re

def check_password_complexity(password):
    score = 0
    feedback = []

    # 1. Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # 2. Uppercase Letter Check
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Include at least one uppercase letter (A-Z).")

    # 3. Lowercase Letter Check
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Include at least one lowercase letter (a-z).")

    # 4. Digit/Number Check
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Include at least one numeric digit (0-9).")

    # 5. Special Character Check
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("Include at least one special character (!@#$%^&* etc.).")

    # Evaluation Output
    print("\n" + "=" * 50)
    print("        PASSWORD STRENGTH EVALUATION REPORT")
    print("=" * 50)

    if score >= 6:
        strength = "VERY STRONG 💪"
    elif score >= 4:
        strength = "STRONG 👍"
    elif score >= 3:
        strength = "MODERATE ⚠️"
    else:
        strength = "WEAK ❌"

    print(f"Overall Strength: {strength}")
    print(f"Complexity Score: {score} / 6")
    print("-" * 50)

    if feedback:
        print("Suggestions for Improvement:")
        for item in feedback:
            print(f" - {item}")
    else:
        print("Great job! Your password meets strong security standards.")
    print("=" * 50)

if __name__ == "__main__":
    print("==================================================")
    print("    CodeAlpha Cyber Security Internship - Task 3")
    print("             Password Complexity Checker")
    print("==================================================")
    
    user_pass = input("\nEnter password to test: ")
    check_password_complexity(user_pass)