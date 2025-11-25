def read_file(path: str) -> str:
    """
    Czyta plik i zwraca string

    Args:
        path (str): Input text.

    Returns:
        str: String
    """
    with open(path, encoding="utf-8") as f:
        return f.read()


def count_words(text: str) -> int:
    """
    Zwraca liczbę słów

    Args:
        text (str): Input text.

    Returns:
        int: Number of words.
    """
    return len(text.split())

def count_unique_words(text: str) -> int:
    """
    Zwraca unikalną liczbę słów liczbę słów

    Args:
        text (str): Input text.

    Returns:
        int: Number of unique words.
    """
    return len(set(text.split()))

def count_lines(text: str) -> int:
    """
    Zwraca liczbę linii

    Args:
        text (str): Input text.

    Returns:
        int: Number of lines.
    """
    return len(text.splitlines())

def count_chars(text: str) -> int:
    """
    Zwraca ilość znaków

    Args:
        text (str): Input text.

    Returns:
        int: Number of chars.
    """
    return len(text)