FREE_STYLES = ["tsar", "lenin", "prison"]

STYLE_MAX_TOKENS = {
    "lenin": 330,
    "tsar": 280,
    "prison": 260,
    "babka": 350,
    "professor": 350,
    "migrant": 300,
    "cop": 260,
    "fem": 330,
    "zoomer": 330,
    "gopnik": 270,
    "coach": 340,
    "dushnila": 350,
    "tarolog": 320,
    "gamer": 300,
    "kavkazec": 310,
    "pirate": 300,
    "mom": 320
}


STYLE_NAMES = {
    "lenin": "Ленин ☭", "tsar": "Царь 👑", "prison": "Зек ⛓", "babka": "Бабка 👵", "professor": "Профессор 🧪",
    "migrant": "Мигрант 👷‍♂️", "cop": "Полицейский 👮‍♂️", "fem": "Феминистка ♀", "coach": "Инфоцыган 💸", "dushnila": "Душнила 🤓",
    "tarolog": "Таролог 🔮", "gamer": "Геймер 🎮", "kavkazec": "Кавказец 🍷", "pirate": "Пират 🏴‍☠️", "zoomer": "Зумер ⚡", "gopnik": "Гопник 🧢",
    "mom": "Мама 🤱"
}

STYLE_MAPPING = {
    "ленин": "lenin",
    "царь": "tsar",
    "зек": "prison",
    "бабка": "babka",
    "профессор": "professor",
    "мигрант": "migrant", "равшан": "migrant",
    "полицейский": "cop", "мент": "cop",
    "феминистка": "fem", "фемка": "fem",
    "зумер": "zoomer",
    "гопник": "gopnik",
    "инфоцыган": "coach", "коуч": "coach",
    "душнила": "dushnila",
    "таролог": "tarolog",
    "геймер": "gamer",
    "кавказец": "kavkazec", "тамада": "kavkazec",
    "пират": "pirate",
    "мама": "mom", "мамуля": "mom", "сынок": "mom", "сын": "mom"
}

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHARACTERS_DIR = os.path.join(BASE_DIR, "characters")

def load_styles():
    loaded = {}
    if os.path.exists(CHARACTERS_DIR):
        for filename in sorted(os.listdir(CHARACTERS_DIR)):
            if filename.endswith(".md") or filename.endswith(".txt"):
                key = os.path.splitext(filename)[0]
                file_path = os.path.join(CHARACTERS_DIR, filename)
                with open(file_path, "r", encoding="utf-8") as f:
                    loaded[key] = f.read().strip()
    return loaded

STYLES = load_styles()

def reload_styles():
    global STYLES
    STYLES = load_styles()
    return STYLES
