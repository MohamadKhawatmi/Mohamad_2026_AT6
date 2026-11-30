from validator import UserInputValidator

validator1 = UserInputValidator()
Validator2 = UserInputValidator()

result1 = validator1.validate_positive_integers(["4", "Mohamad", "-5", "4.5", "9"])
result2 = Validator2.validate_positive_integers(["12", "-3", "Noroff", "2.5", "0", "6"])

print("Result 1:", result1)
print("Result 2:", result2)