def meme_rating(votes: list[str]) -> list[tuple[str, int]]:
    counts = {}
    for vote in votes:
        counts[vote] = counts.get(vote, 0) + 1
    return sorted(counts.items(), key=lambda item: -item[1])
