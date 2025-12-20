import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from zad_1 import is_palindrome
def test_is_palindrome():
    assert is_palindrome("Arek") == False