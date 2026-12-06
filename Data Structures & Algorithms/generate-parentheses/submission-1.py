class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        all_parenthesis = []
        def placeParenthesis(opened: int, closed: int, current_string: str):
            if opened == closed == n:
                all_parenthesis.append(current_string)
                return
            
            # Add a ( opening parenthesis
            if opened < n:
                placeParenthesis(opened + 1, closed, current_string + '(')
            
            # Add a ) closing parenthesis
            if closed < opened:
                placeParenthesis(opened, closed + 1, current_string + ')')

        placeParenthesis(0, 0, "")
        return all_parenthesis
        