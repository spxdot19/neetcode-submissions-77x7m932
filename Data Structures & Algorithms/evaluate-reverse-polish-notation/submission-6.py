class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i == "+":
                    # print(stack.pop())
                    # print(stack.pop())
                    # break
                stack.append(stack.pop()+stack.pop())
            elif i == "-":
                first = stack.pop()
                sec = stack.pop()
                stack.append(sec-first)
            elif i == '*':
                stack.append(stack.pop()*stack.pop())
            elif i == '/':
                first = stack.pop()
                sec = stack.pop()
                stack.append(int(float(sec)/first))
            else: stack.append(int(i))
        #         # break
        # for c in tokens:
        #     if c == "+":
        #         stack.append(stack.pop() + stack.pop())
        #     elif c == "-":
        #         a, b = stack.pop(), stack.pop()
        #         stack.append(b - a)
        #     elif c == "*":
        #         stack.append(stack.pop() * stack.pop())
        #     elif c == "/":
        #         a, b = stack.pop(), stack.pop()
        #         stack.append(int(float(b) / a))
        #     else:
        #         stack.append(int(c))
        return stack[0]
