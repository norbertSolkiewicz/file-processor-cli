import pytest
from processor import read_file, count_words, count_unique_words, count_lines, count_chars

def test_count_words():
        assert count_words("Ala ma ma") == 3
        assert count_words("  Ala  ma   ko ta ") == 4
        assert count_words("") == 0


def test_count_unique_words():
    assert count_unique_words("ma Ala ma kota ma") == 3
    assert count_unique_words("Alamakota") == 1
    assert count_unique_words("") == 0

def test_count_lines():
    assert count_lines("Ala\nma\nkota") == 3
    assert count_lines("\n\n") == 2
    assert count_lines("Ala ma ma") == 1

def test_count_chars():
    assert count_chars("Ala ma ma") == 9
    assert count_chars("Aląmękóta") == 9
    assert count_chars("") == 0

def test_read_file():
    assert read_file("sample.txt").strip() == "ala ma kota"