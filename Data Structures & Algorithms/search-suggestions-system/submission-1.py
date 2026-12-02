from collections import defaultdict
import bisect

class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)
        self.words = []

class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        parent = TrieNode()
        parent.words = products
        
        for p in products:
            curr = parent
            for c in p:
                curr = curr.children[c]
                idx = bisect.bisect_left(curr.words, p)
                curr.words.insert(idx, p)
        
        curr = parent
        res = []
        for c in searchWord:
            curr = curr.children[c]
            res.append(curr.words[:3])

        return res