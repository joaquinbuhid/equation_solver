"""Validadores"""
class Validators:
    @staticmethod
    def is_valid_equation(eq: str) -> bool:
        try:
            return "=" in eq and len(eq.split("=")) == 2
        except:
            return False
