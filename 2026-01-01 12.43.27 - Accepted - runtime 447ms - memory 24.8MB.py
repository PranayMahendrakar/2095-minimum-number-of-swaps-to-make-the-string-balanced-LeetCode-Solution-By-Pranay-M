class Solution:
    def minSwaps(self, s: str) -> int:
        # Count unmatched closing brackets
        # Every swap can fix 2 unmatched brackets
        unmatched = 0
        max_unmatched = 0
        for c in s:
            if c == '[':
                unmatched -= 1
            else:  # c == ']'
                unmatched += 1
            max_unmatched = max(max_unmatched, unmatched)
        # Each swap fixes 2 unmatched brackets
        return (max_unmatched + 1) // 2