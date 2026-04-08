from solution import Solution


def test_merge_same_length():
    sol = Solution()
    assert sol.mergeAlternately("abc", "pqr") == "apbqcr"


def test_merge_word2_longer():
    sol = Solution()
    assert sol.mergeAlternately("ab", "pqrs") == "apbqrs"


def test_merge_word1_longer():
    sol = Solution()
    assert sol.mergeAlternately("abcd", "pq") == "apbqcd"


def test_empty_strings():
    sol = Solution()
    assert sol.mergeAlternately("", "") == ""
