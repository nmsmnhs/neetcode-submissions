class TrieNode:
    def __init__(self):
        self.children = dict()
        self.end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.end = True

    def search(self, word: str) -> bool:
        def suf_search(node, idx):
            cur = node

            for i in range(idx, len(word)):               
                c = word[i]
                if c == '.':
                    for n in cur.children.values():
                        if suf_search(n, i+1):
                            return True
                    return False
                else:
                    if c not in cur.children:
                        return False
                    cur = cur.children[c]
            return cur.end

        return suf_search(self.root, 0)

        
        
