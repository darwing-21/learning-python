from solution import Solution


def test_merge_same_length():
    sol = Solution()
    assert sol.mergeAlternately("abc", "pqr") == "apbqcr"
    assert sol.mergeAlternately("ab", "pqrs") == "apbqrs"
    assert sol.mergeAlternately("abcd", "pq") == "apbqcd"
    assert sol.mergeAlternately("", "") == ""


def test_find_difference():
    sol = Solution()
    assert sol.findTheDifference("abcd", "abcde") == "e"
    assert sol.findTheDifference("", "y") == "y"