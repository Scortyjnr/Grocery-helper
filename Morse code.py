# Dictionary for Morse code
MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.', 'G': '--.', 'H': '....', 
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....', 
    '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----', ',': '--..--', '.': '.-.-.-',
    '?': '..--..', '/': '-..-.', '-': '-....-', '(': '-.--.', ')': '-.--.-', '@': '.--.-.', '&': '.-...'
}

# Function to convert text to Morse code
def text_to_morse(text):
    morse_code = ''
    for char in text.upper():
        if char in MORSE_CODE_DICT:
            morse_code += MORSE_CODE_DICT[char] + ' '
        elif char == ' ':
            morse_code += '/ '  # Separates words with '/'
    return morse_code.strip()

# Function to convert Morse code to text
def morse_to_text(morse):
    morse += ' '
    decoded_text = ''
    morse_char = ''
    for symbol in morse:
        if symbol != ' ':
            morse_char += symbol
        else:
            if morse_char == '/':
                decoded_text += ' '
            elif morse_char in MORSE_CODE_DICT.values():
                decoded_text += list(MORSE_CODE_DICT.keys())[list(MORSE_CODE_DICT.values()).index(morse_char)]
            morse_char = ''
    return decoded_text

# Main code to get user input
while True:
    print("Choose option:")
    print("1. Text to Morse Code")
    print("2. Morse Code to Text")
    print("3.Learn Morse code")
    print('4.Exit')
    choice = input("Enter choice (1/2/3/4): ")
    
    if choice == '1':
        text = input("Enter text to convert to Morse code: ")
        print("Morse code: " + text_to_morse(text))
    elif choice == '2':
        morse = input("Enter Morse code to convert to text (use '/' for spaces): ")
        print("Text: " + morse_to_text(morse))
    
    elif choice =='3':
         print('A' '.-', 'B' '-...', 'C' '-.-.', 'D' '-..', 'E' '.', 'F' '..-.', 'G' '--.', 'H' '....', 
    'I' '..', 'J' '.---', 'K' '-.-', 'L' '.-..', 'M' '--', 'N' '-.', 'O' '---', 'P' '.--.', 
    'Q' '--.-', 'R' '.-.', 'S' '...', 'T' '-', 'U' '..-', 'V' '...-', 'W' '.--', 'X' '-..-', 
    'Y' '-.--', 'Z' '--..', '1' '.----', '2' '..---', '3' '...--', '4' '....-', '5' '.....', 
    '6' '-....', '7' '--...', '8' '---..', '9' '----.', '0' '-----', ',' '--..--', '.' '.-.-.-',
    '?' '..--..', '/' '-..-.', '-' '-....-', '(' '-.--.', ')' '-.--.-', '@' '.--.-.', '&' '.-...')
    
    
    elif choice == '':
        break
    else:
        print("Invalid choice. Please try again.")