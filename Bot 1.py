import random
import re


class Chatbot:
    def __init__(self, name: str = "Раян", style: str = "дружній"):
        self.name = name
        self.style = style
        self.jokes = [
            "-Чому програмісти плутають Гелловін і Різдво? – Бо Oct 31 == Dec 25.",
            "Програміст заходить у бар, замовляє 1 кухоль пива, 0 кухлів пива, 999999999 кухлів пива, -1 кухоль пива, і запитує, де тут туалет? Бар згорає.",
            "У коді немає багів — є лише незадокументовані фічі, які раптово активуються під час демонстрації проєкту.",
            "Коли код працює з першого разу без жодної помилки у Visual Studio, стає ще страшніше, ніж коли вилітає 50 червоних попереджень.",
        ]
        # Теми -> ключові слова / фрази
        self.topics = {
            "greeting": ["привіт", "вітаю", "добрий вечір", "hello", "hi"],
            "joke": ["жарт", "пожартуй", "смішне", "joke"],
            "help": ["допомога", "команди", "допоможи", "help"],
            "exit": ["вихід", "бувай", "до зустрічі", "exit", "q"],
        }
        # Тема -> список можливих відповідей
        self.responses = {
            "greeting": [
                "Привіт! Як справи?",
                "Вітаю! Чим можу допомогти?",
                "Ку-ку! Готовий до роботи.",
            ],
            "joke": self.jokes,
            "help": [
                "Доступні команди: 'привіт', 'вітаю', 'добрий вечір', 'hello', 'жарт', 'допомога', 'вихід'."
            ],
            "exit": [
                "До зустрічі! Було приємно поспілкуватися.",
                "Бувай! Заходь ще, коли знадобиться допомога.",
            ],
            "unknown": [
                "Ой, я тебе не зрозумів. Напиши 'допомога', щоб побачити список команд.",
                "Хм, цікава фраза, але я ще не знаю, що на неї відповісти.",
            ],
        }
        self.unknown_phrases: list[str] = []

    def _clean_text(self, user_text: str) -> str:
        return re.sub(r"[^\w\s]", " ", user_text.lower()).strip()

    def analyze(self, user_text: str) -> str:
        cleaned = self._clean_text(user_text)
        words = cleaned.split()

        best_topic = "unknown"
        best_score = 0

        for topic, keywords in self.topics.items():
            score = 0
            for kw in keywords:
                kw_clean = kw.lower().strip()
                if " " in kw_clean:
                    if kw_clean in cleaned:
                        score += 1
                else:
                    if kw_clean in words:
                        score += 1

            if score > best_score:
                best_score = score
                best_topic = topic

        return best_topic

    def get_response(self, user_text: str) -> str:
        topic = self.analyze(user_text)
        if topic == "unknown" and user_text.strip():
            self.unknown_phrases.append(user_text.strip())
        return random.choice(self.responses[topic])

    def is_exit(self, user_text: str) -> bool:
        return self.analyze(user_text) == "exit"

    def get_unknown_report(self) -> str:
        if not self.unknown_phrases:
            return "Невідомих фраз під час сесії не було."
        items = "\n".join(f"  - {phrase}" for phrase in self.unknown_phrases)
        return f"Невідомі фрази ({len(self.unknown_phrases)}):\n{items}"


def run_tests(bot: Chatbot) -> None:
    test_cases = [
        ("привіт", "greeting"),
        ("добрий вечір, Раяне", "greeting"),
        ("розкажи жарт будь ласка", "joke"),
        ("мені потрібна допомога", "help"),
        ("q", "exit"),
        ("хочу вихід з програми", "exit"),
        ("кавун", "unknown"),
        ("привіт і жарт", "greeting"),
        ("жарт, а потім ще один жарт", "joke"),
        ("щось зовсім незрозуміле", "unknown"),
    ]

    print("\n=== ТАБЛИЦЯ ТЕСТІВ (10 ФРАЗ) ===")
    print(f"{'Фраза':<30} | {'Очікувана':<10} | {'Отримано':<10} | {'Статус'}")
    print("-" * 64)

    for phrase, expected in test_cases:
        actual = bot.analyze(phrase)
        status = "✓" if actual == expected else "✗"
        print(f"{phrase:<30} | {expected:<10} | {actual:<10} | {status}")

    bot.unknown_phrases.clear()
    print("-" * 64 + "\n")


def main() -> None:
    bot = Chatbot(name="Райм")
    run_tests(bot)
    print(f"Hello! My name is {bot.name}. Напиши 'допомога' або 'вихід'.")

    while True:
        user_text = input("Ти: ")
        reply = bot.get_response(user_text)
        print(f"{bot.name}: {reply}")

        if bot.is_exit(user_text):
            print(f"{bot.name}: {bot.get_unknown_report()}")
            break


if __name__ == "__main__":
    main()