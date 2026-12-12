def length_of_longest_substring(s: str) -> int:
    last_seen = {}      # most recent index of the character
    left = 0
    largest = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1

        last_seen[ch] = right
        largest = max(largest, right - left + 1)

    return largest


if __name__ == "__main__":
    s = input("Enter a string: ")
    print("Length of the longest substring without repeating characters:",
          length_of_longest_substring(s))