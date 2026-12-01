class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        letter_map = defaultdict(str)
        for i, c in enumerate(order):
            letter_map[c] = chr(ord("a") + i)

        for i, word in enumerate(words):
            new_word = []
            for c in word:
                new_word.append(letter_map[c])
            words[i] = "".join(new_word)
        
        for i in range(1, len(words)):
            if words[i - 1] > words[i]:
                return False
        
        return True