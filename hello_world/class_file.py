from typing import Union

class Calculate:
    """Simple calculator for testing"""
    def __init__(self) -> None:
        pass

    def addition(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        return a + b
    
    def minus(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        return a - b
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        return a * b
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        return a / b
    
    def percentage(self, a: Union[int, float], b: Union[int, float]) -> str:
        x = str()
        return f"{str(b / a * 100)}%"
