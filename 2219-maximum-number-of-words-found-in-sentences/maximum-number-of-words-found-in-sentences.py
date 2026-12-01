class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_count = 0

        for sentence in sentences:
            cur_count = len(sentence.split())

            max_count = max(max_count, cur_count)
        
        return max_count

