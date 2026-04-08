from solution import Solution


def main():
    sol = Solution()

    print(sol.mergeAlternately("abc", "pqr"))   
    print(sol.mergeAlternately("ab", "pqrs"))  
    print(sol.mergeAlternately("abcd", "pq"))   


if __name__ == "__main__":
    main()
