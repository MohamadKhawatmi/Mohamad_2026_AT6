class UserInputValidator:
    def validate_positive_integers(self, values):
        new_values = []
        for v in values:
            try:
                number = int(v)
            except ValueError:
                continue
            if number > 0:
                new_values.append(number)
                
        self.display_message()
        return new_values
    
    def display_message(self):
        print("Validation completed")