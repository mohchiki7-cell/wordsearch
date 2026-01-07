# Word Search Book Generator Engine
# Author: Your Name
# Purpose: Generate a fully unique word search puzzle book (130 pages)

import random
import string

class WordSearchEngine:
    def init(self):
        self.used_titles = set()
        self.used_word_sets = []
        self.used_grids = set()
        self.used_quotes = set()

    def generate_title(self, base):
        counter = 1
        title = base
        while title in self.used_titles:
            counter += 1
            title = f"{base} {counter}"
        self.used_titles.add(title)
        return title

    def generate_word_list(self, theme_words, size=15):
        random.shuffle(theme_words)
        candidate = set(theme_words[:size])

        for existing in self.used_word_sets:
            overlap = candidate.intersection(existing)
            if len(overlap) / size > 0.2:
                return self.generate_word_list(theme_words, size)

        self.used_word_sets.append(candidate)
        return list(candidate)

    def generate_grid(self, grid_size):
        grid = [
            [random.choice(string.ascii_uppercase) for _ in range(grid_size)]
            for _ in range(grid_size)
        ]
        grid_signature = str(grid)
        if grid_signature in self.used_grids:
            return self.generate_grid(grid_size)
        self.used_grids.add(grid_signature)
        return grid

    def generate_quote(self, base_quote):
        quote = base_quote
        counter = 1
        while quote in self.used_quotes:
            counter += 1
            quote = f"{base_quote} ({counter})"
        self.used_quotes.add(quote)
        return quote


def get_grid_size_by_difficulty(index):
    if index < 30:
        return 10   # Easy
    elif index < 70:
        return 12   # Medium
    elif index < 110:
        return 14   # Hard
    else:
        return 16   # Very Hard


def generate_book(total_puzzles=130):
    engine = WordSearchEngine()
    book = []

    base_words = [
        "CALM","FOCUS","BALANCE","STRENGTH","PEACE","ENERGY","GROWTH","HOPE",
        "WISDOM","CLARITY","PATIENCE","COURAGE","MINDFUL","INSPIRE","REFRESH",
        "BREATHE","STILLNESS","FLOW","AWARENESS","RESILIENCE","SERENITY",
        "CONFIDENCE","DISCIPLINE","VISION","HARMONY","INTENT","GRATITUDE"
    ]

    base_quote = "Progress begins with a single focused moment"

    for i in range(total_puzzles):
        difficulty_grid = get_grid_size_by_difficulty(i)

        title = engine.generate_title(f"Puzzle {i+1}")
        words = engine.generate_word_list(base_words, size=12)
        grid = engine.generate_grid(difficulty_grid)
        quote = engine.generate_quote(base_quote)

        book.append({
            "id": i + 1,
            "title": title,
            "grid_size": difficulty_grid,
            "grid": grid,
            "words": words,
            "quote": quote
        })

    return book


if name == "main":
    puzzles = generate_book()
    print(f"Generated {len(puzzles)} unique puzzles successfully.")
