def evaluate_postfix(postfix):
    """
    Evaluate a postfix expression using a stack.

    postfix: a list like [ 3, 5, 2, '*', '+']
    returns: the calculated result
    """
    stack = []

    for token in postfix:
        if isinstance(token, (int, float)):
            stack.append(token) # push number onto stack
        elif token in ['+', '-', '*', '/', '%', '//', '^']:
            right = stack.pop()
            left = stack.pop()
            if token == '+':
                result = left + right
            elif token == '-':
                result = left - right
            elif token == '*':
                result = left * right
            elif token == '/':
                if right == 0:
                    raise ValueError("Division by zero")
                result = left / right
            elif token == '%':
                result = left % right
            elif token == '//':
                result = left // right
            elif token == '^':
                result = left ** right

            stack.append(result)
    
    return stack[0]

# Your custom test
"""
result5 = evaluate_postfix([5, 3, '+', 2, '*'])  # (5 + 3) * 2 = 16
print(f"My test: {result5}")

print("Testing new operators!")
print("=" * 50)

# Test modulo: 10 % 3 = 1
result1 = evaluate_postfix([10, 3, '%'])
print(f"10 % 3 = {result1} (Expected: 1)")

# Test floor division: 10 // 3 = 3
result2 = evaluate_postfix([10, 3, '//'])
print(f"10 // 3 = {result2} (Expected: 3)")

# Test exponent: 2 ^ 3 = 8
result3 = evaluate_postfix([2, 3, '^'])
print(f"2 ^ 3 = {result3} (Expected: 8)")

# Complex test: (5 + 3) ^ 2 = 64
result4 = evaluate_postfix([5, 3, '+', 2, '^'])
print(f"(5 + 3) ^ 2 = {result4} (Expected: 64)")
"""

def infix_to_postfix(tokens):
    """
    Convert infix notation to postfix using Shunting Yard algorithm.

    tokens: a list like [3,'+', '*', 2]
    returns: postfix list like[3, 5, 2, '*', '+']
    """

    output = []
    operator_stack = []

    precedence = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '//': 2,
        '%': 2,
        '^': 3
    }

    for token in tokens:
        if isinstance(token, (int, float)):
            output.append(token)
        elif token in precedence:
            while operator_stack and operator_stack[-1] != '(' and precedence[operator_stack[-1]] >= precedence[token]:
                output.append(operator_stack.pop())

            operator_stack.append(token)
        elif token == '(':
            operator_stack.append(token)
        elif token == ')':
            while operator_stack[-1] != '(':
                output.append(operator_stack.pop())
            operator_stack.pop()

    while operator_stack:
        output.append(operator_stack.pop())

    return output

"""
# Test parentheses support
print("\nTesting Parentheses!")
print("=" * 50)

# Test 1: (3 + 5) * 2 = 16
infix1 = ['(', 3, '+', 5, ')', '*', 2]
postfix1 = infix_to_postfix(infix1)
print(f"Infix: {infix1}")
print(f"Postfix: {postfix1}")
print(f"Expected: [3, 5, '+', 2, '*']")
print(f"Result: {evaluate_postfix(postfix1)}")
print(f"Expected result: 16")
print()

# Test 2: 3 + (5 * 2) = 13
infix2 = [3, '+', '(', 5, '*', 2, ')']
postfix2 = infix_to_postfix(infix2)
print(f"Infix: {infix2}")
print(f"Postfix: {postfix2}")
print(f"Expected: [3, 5, 2, '*', '+']")
print(f"Result: {evaluate_postfix(postfix2)}")
print(f"Expected result: 13")
print()

# Test 3: ((2 + 3) * 4) + 5 = 25
infix3 = ['(', '(', 2, '+', 3, ')', '*', 4, ')', '+', 5]
postfix3 = infix_to_postfix(infix3)
print(f"Infix: {infix3}")
print(f"Postfix: {postfix3}")
print(f"Result: {evaluate_postfix(postfix3)}")
print(f"Expected result: 25")
"""

def string_to_tokens(expression):
    """
    convert a string expression into a list of tokens.

    expression: a string like "3 + 5 * 2"
    returns: a list like [3, '+', 5, '*', 2]
    """
    tokens = []
    i = 0 # index to track position in string

    while i < len(expression):
        if expression[i] == ' ':
            i += 1
            continue

        elif expression[i].isdigit() or expression[i] == '.':
            num_str = ''
            while i < len(expression)and (expression[i].isdigit() or expression[i] == '.'):
                num_str += expression[i]
                i += 1
            tokens.append(float(num_str))

        # Handle // before other operators
        elif expression[i] == '/':
            if i + 1 < len(expression) and expression[i + 1] == '/':
                tokens.append('//')
                i += 2
            else:
                tokens.append('/')
                i += 1
        # handle other operators and  parentheses.
        elif expression[i] in '+-*%^()':
            tokens.append(expression[i])
            i += 1
    
    return tokens

"""
# Test the tokenizer!
print("\nTesting Tokenizer!")
print("=" * 50)

test1 = "3 + 5 * 2"
tokens1 = string_to_tokens(test1)
print(f"Input: '{test1}'")
print(f"Tokens: {tokens1}")
print()

test2 = "(3.14 + 5) * 2"
tokens2 = string_to_tokens(test2)
print(f"Input: '{test2}'")
print(f"Tokens: {tokens2}")
print()

test3 = "10 // 3 + 1"
tokens3 = string_to_tokens(test3)
print(f"Input: '{test3}'")
print(f"Tokens: {tokens3}")
"""

def calculate(expression):
    """
    Complete calculator: takes a string and returns the result.

    expression: a string like "3 + 5 * 2"
    returns: the calculated result
    """
    # convert string to tokens
    tokens = string_to_tokens(expression)
    #print(f"Tokens: {tokens}")

    # convert infix to postfix
    postfix = infix_to_postfix(tokens)
    #print(f"Postfix: {postfix}")

    # evaluate the postfix
    result = evaluate_postfix(postfix)

    return result

# THE COMPLETE CALCULATOR TEST!
"""
print("\n" + "=" * 50)
print("COMPLETE CALCULATOR - FROM STRING TO ANSWER!")
print("=" * 50)
"""

expressions = [
    "3 + 5 * 2",
    "(3 + 5) * 2", 
    "10 / 2 + 3",
    "2 ^ 3",
    "10 % 3",
    "10 // 3",
    "((2 + 3) * 4) + 5",
    "3.14 * 2"
]

for expr in expressions:
    print(f"\nExpression: {expr}")
    result = calculate(expr)
    print(f"Answer: {result}")
    print("-" * 50)

def interactive_mode():
    """
    Run the calculator in interactive mode.
    User can type expressions and get answers.
    """
    """
    print("=" * 50)
    print("CALCULATOR - Interactive Mode")
    print("Type an expression (or 'quit' to exit)")
    print("Examples: 3 + 5, (2 + 3) * 4, 2 ^ 3")
    print("=" * 50)
    """

    while True:
        expr = input("\nEnter expression: ")

        if expr == 'quit':
            break

        try:
            result = calculate(expr)
            print(f"Answer: {result}")
        except Exception as e:
            print(f"Error: {e}")
    print("\nGoodbye!")


interactive_mode()