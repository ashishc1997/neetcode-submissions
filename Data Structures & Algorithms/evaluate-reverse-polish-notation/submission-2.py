class Solution:
    def is_integer(self,s):
        try:
            int(s)
            return True
        except ValueError:
            return False
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if self.is_integer(i):
                stack.append(int(i))
            else:
                b = stack.pop()
                a = stack.pop()
                if i == '+':
                    _ = a+b
                    stack.append(_)
                elif i == '-':
                    _ = a-b
                    stack.append(_)
                elif i == '*':
                    _ = a*b
                    stack.append(_)
                else:
                    _ = int(a/b)
                    stack.append(_)
        
        return stack[0]
        


        