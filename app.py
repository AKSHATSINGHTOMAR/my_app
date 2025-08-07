#!/usr/bin/env python3
"""
Main application module
"""

import datetime
import random

class Calculator:
    """Simple calculator class"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def multiply(self, a, b):
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def get_history(self):
        return self.history

def generate_random_numbers(count=5):
    """Generate random numbers"""
    return [random.randint(1, 100) for _ in range(count)]

def main():
    print("Welcome to My App!")
    print(f"Current time: {datetime.datetime.now()}")
    
    calc = Calculator()
    numbers = generate_random_numbers()
    
    print(f"Random numbers: {numbers}")
    print(f"Sum: {calc.add(numbers[0], numbers[1])}")
    print(f"Product: {calc.multiply(numbers[2], numbers[3])}")

if __name__ == "__main__":
    main()