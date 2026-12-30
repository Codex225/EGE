def sad_view(text):
    result = {}
    for i, word in enumerate(text.split()):
        low = word.lower()
        seen = set()
        for j, ch in enumerate(low):
            if ch.isalpha() and ch not in seen:
                seen.add(ch)
                result.setdefault(ch, []).append((i, j))
    for pairs in result.values():
        pairs.sort()
    return result

rain = "It was raining hard"
print(sad_view(rain))