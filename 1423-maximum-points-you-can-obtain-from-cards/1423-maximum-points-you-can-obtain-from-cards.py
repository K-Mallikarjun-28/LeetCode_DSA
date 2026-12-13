class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)

        current_score = sum(cardPoints[:k])
        max_score = current_score
        right_index = n - 1

        for left_index in range(k - 1, -1, -1):
            current_score = current_score - cardPoints[left_index] + cardPoints[right_index]
            right_index -= 1
            if current_score > max_score:
                max_score = current_score

        return max_score