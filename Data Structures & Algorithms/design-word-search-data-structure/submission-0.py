class TreeNode:
    letter: str
    is_word: bool
    children: dict[str, TreeNode]
    
    def __init__(self, letter: str, is_word: bool = False):
        self.letter = letter
        self.is_word = is_word
        self.children = {}

class WordDictionary:
    root: TreeNode

    def __init__(self):
        self.root = TreeNode("")
        
    def addWord(self, word: str) -> None:
        current = self.root
        for i, letter in enumerate(word):
            if letter in current.children:
                current = current.children[letter]
            else:
                current.children[letter] = TreeNode(letter)
                current = current.children[letter]

        current.is_word = True

    def search(self, word: str, start_node: Optional[TreeNode] = None) -> bool:
        current = start_node if start_node else self.root 
        for i, letter in enumerate(word):
            if letter == '.':
                return any(self.search(word[i + 1:], child_node) for child_letter, child_node in current.children.items())
            else:
                if letter in current.children:
                    current = current.children[letter]
                else:
                    return False

        if not current.is_word:
            return False

        return True
        
