def no_of_words(text) -> int:
    return len(text.split())

def character_count(text : str) -> dict[str, int]:
    count = {}
    for char in text.lower():
        count[char] = count.get(char, 0) + 1
    return count

def sorted_character_count(text: str):
    count = {}
    for char in text.lower():
        count[char] = count.get(char, 0) + 1

    count_list = []
    for ch, n in count.items():
        count_list.append({"char": ch, "num": n})

    def sort_on(item):
        return item["num"]

    count_list.sort(reverse=True, key=sort_on)
    return count_list