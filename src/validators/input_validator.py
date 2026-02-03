from src.utils.exceptions import InputValidationError

class InputValidator:
    @staticmethod
    def validate_target_text(text: str):
        # Sub-step 8.1.2: Validation Rules
        if not text or len(text.strip()) == 0:
            raise InputValidationError("Error: Input text cannot be empty.")
            
        if len(text) < 5:
            raise InputValidationError("Error: Input too short. Minimum 5 characters required.")
            
        if len(text) > 10000:
            raise InputValidationError("Error: Input too large. Maximum 10,000 characters allowed.")
        
        return True
