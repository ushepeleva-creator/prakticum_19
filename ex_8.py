class MorseMsg:
    """Decodes Morse code messages to English or Russian and extracts vowels/consonants."""    MORSE_ENG = {
        '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D',
        '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H',
        '..': 'I', '.---': 'J', '-.-': 'K', '.-..': 'L',
        '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P',
        '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
        '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X',
        '-.--': 'Y', '--..': 'Z'
    }

    MORSE_RU = {
        '.-': 'А', '-...': 'Б', '.--': 'В', '--.': 'Г',
        '-..': 'Д', '.': 'Е', '...-': 'Ж', '--..': 'З',
        '..': 'И', '.---': 'Й', '-.-': 'К', '.-..': 'Л',
        '--': 'М', '-.': 'Н', '---': 'О', '.--.': 'П',
        '.-.': 'Р', '...': 'С', '-': 'Т', '..-': 'У',
        '..-.': 'Ф', '....': 'Х', '-.-.': 'Ц', '---.': 'Ч',
        '----': 'Ш', '--.-': 'Щ', '-.--': 'Ъ', '-..-': 'Ы',
        '-.-.': 'Ь', '..-.': 'Э', '..--': 'Ю', '.-.-': 'Я'
    }
    VOWELS_ENG = set('AEIOU')
    VOWELS_RU = set('АЕЁИОУЭЫЮЯ')

    def __init__(self, code):
        """
        Initializes a Morse code message.

        Args:
            code: String containing Morse code with spaces between symbols.
        """
        self.code = code
        self.symbol = code.split(' ')

    def __str__(self):
        """Returns the original Morse code string."""
        return self.code

    def eng_decode(self):
        """
        Decodes Morse code to English.

        Returns:
            English string, '?' for unknown symbols.
        """
        result = ''
        for symbol in self.symbol:
            result += self.MORSE_ENG.get(symbol, '?')
        return result

    def ru_decode(self):
        """
        Decodes Morse code to Russian.

        Returns:
            Russian string, '?' for unknown symbols.
        """
        result = ''
        for symbol in self.symbol:
            result += self.MORSE_RU.get(symbol, '?')
        return result

    def get_vowels(self, lang):
        """
        Extracts vowels from decoded message.

        Args:
            lang: 'eng' for English or 'ru' for Russian.

        Returns:
            List of vowel characters in the message.
        """
        if lang == 'eng':
            text = self.eng_decode()
            vowels = self.VOWELS_ENG
        else:
            text = self.ru_decode()
            vowels = self.VOWELS_RU
        return [char for char in text if char in vowels]

    def get_consonants(self, lang):
        """
        Extracts consonants from decoded message.

        Args:
            lang: 'eng' for English or 'ru' for Russian.

        Returns:
            List of consonant characters in the message.
        """
        if lang == 'eng':
            text = self.eng_decode()
            vowels = self.VOWELS_ENG
        else:
            text = self.ru_decode()
            vowels = self.VOWELS_RU
        return [char for char in text if char not in vowels]


msg_1 = MorseMsg('.--. .-. .. .-- . -  -- .. .-.')
msg_2 = MorseMsg('.... . .-.. .-.. ---  .-- --- .-. .-.. -..')
print(msg_1.get_vowels('ru'))
print(msg_2.get_vowels('eng'))
print(msg_1.get_consonants('ru'))
print(msg_2.get_consonants('eng'))
print(msg_1.ru_decode())
print(msg_2.eng_decode())
