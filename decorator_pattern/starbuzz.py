"""
Title: starbuzz
Description: This script demonstrates the use of a standard header template.
Author: WhoAmIreal
Date: 2026-02-08
Version: 1.0

Usage:
    python starbuzz.py [arguments]

Notes:
    - This script does XYZ.

Changelog:
    2026-02-08 - WhoAmIreal - Initial creation
    2026-02-08 - WhoAmIreal - Description of changes made
"""


from abc import ABC, abstractmethod

class Beverage(ABC):
    @abstractmethod
    def get_description(self) -> str:
        pass

    @abstractmethod
    def cost(self) -> float:
        pass    


def main():
    # UT test code here
    print("Hello, World!")
    pass

if __name__ == "__main__":
    main()