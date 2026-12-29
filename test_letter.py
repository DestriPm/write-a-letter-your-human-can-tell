from letter_generator import generate_letter

def test_letter():
    letter = generate_letter()
    assert len(letter) > 0
    assert "AI Agent" in letter
    print("Test passed!")

if __name__ == "__main__":
    test_letter()
