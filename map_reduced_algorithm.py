from collections import defaultdict


def mapper(text: str, temperature: float) -> list[tuple[str, float]]:
    """Transforme une ligne en paires (mot, 1)."""
    pairs = []
    pairs.append((text, temperature))
    return pairs


def reducer(key, values):
    """Additionne les occurrences d'une même clé."""
    return (key, sum(values) / len(values))  # Calculate the average instead of sum


def mapreduce(data: list[list]) -> list[tuple[str, float]]:
    # Étape 1 : Map
    mapped = []
    for line in data:
        mapped.extend(mapper(line[0], line[1]))

    # Étape intermédiaire : Shuffle & Sort (regroupement par clé)
    grouped = defaultdict(list)
    for key, value in mapped:
        grouped[key].append(value)

    # Étape 2 : Reduce
    results = []
    for key, values in grouped.items():
        results.append(reducer(key, values))

    return results


if __name__ == "__main__":
    data = [
        ["Paris", 10],
        ["Londres", 21],
        ["Tokyo", 31],
        ["Paris", 15],
        ["Londres", 25],
        ["Tokyo", 35],
    ]
    for word, count in mapreduce(data):
        print(f"{word} : {count}")
