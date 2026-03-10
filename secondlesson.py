class TextDataset:
    def __init__(self, texts):
        self.texts = texts  # list[str]

    def get_texts(self):
        return self.texts


class Preprocessor:
    def process(self, texts):
        processed_words = []

        for text in texts:
            # lower
            text = text.lower()

            # убрать лишние пробелы
            text = " ".join(text.split())

            # разбить на слова
            words = text.split(" ")

            processed_words.extend(words)

        return processed_words


class Analyzer:
    def analyze(self, words):
        frequency = {}
        unique_words = set()

        for word in words:
            # частоты
            if word in frequency:
                frequency[word] += 1
            else:
                frequency[word] = 1

            # уникальные
            unique_words.add(word)

        return frequency, unique_words


# ======================
# Использование pipeline
# ======================

if __name__ == "__main__":
    texts = [
        "Hello   world",
        "Hello Python",
        "Python is   great"
    ]

    dataset = TextDataset(texts)
    preprocessor = Preprocessor()
    analyzer = Analyzer()

    words = preprocessor.process(dataset.get_texts())
    freq, unique = analyzer.analyze(words)

    print("Words:", words)
    print("Frequency:", freq)
    print("Unique:", unique)
