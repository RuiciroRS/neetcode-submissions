class PrefixTreeNode:
    """
    The idea is a list of elements a-z by their char value 0 - 26 right?
    So from start we go to each of those
    """
    def __init__(self):
        self.children = [None]*26
        self.end = False

class PrefixTree:
    def __init__(self):
        self.root = PrefixTreeNode()
        

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            # this to map from 0 - 25
            i = ord(c) - ord("a")
            if curr.children[i] == None:
                curr.children[i] = PrefixTreeNode()
            curr = curr.children[i]
        curr.end = True

    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            i = ord(c) - ord("a")
            if curr.children[i] == None:
                return False
            curr = curr.children[i]
        return curr.end

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            i = ord(c) - ord("a")
            if curr.children[i] == None:
                return False
            curr = curr.children[i]
        return True
        