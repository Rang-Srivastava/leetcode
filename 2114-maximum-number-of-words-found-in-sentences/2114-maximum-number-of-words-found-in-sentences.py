class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        n=len(sentences)
        max_count=0
        for i in range(n):
            count=len(sentences[i].split())
            if count > max_count:
                max_count=count
        return max_count
            
        