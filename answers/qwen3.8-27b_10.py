import sys

def solve():
    s = input().strip()
    
    # Parse the expression into numbers and operators
    # We need to extract numbers and operators in order
    numbers = []
    operators = []
    i = 0
    n = len(s)
    
    while i < n:
        if s[i].isdigit():
            j = i
            while j < n and s[j].isdigit():
                j += 1
            numbers.append(int(s[i:j]))
            i = j
        else:
            operators.append(s[i])
            i += 1
    
    # Now we have numbers and operators
    # Step 1: Do all + operations from left to right
    # Step 2: Do all * operations from left to right
    # Step 3: Do all - operations from left to right
    
    # We need to be careful: after doing +, the expression changes.
    # Let's think of it differently.
    
    # Actually, let's simulate this properly.
    # The expression is: num0 op0 num1 op1 num2 op2 ... op_{k-1} num_k
    # 
    # Step 1: Process all '+' from left to right.
    # When we process a '+', we combine the two adjacent numbers into one,
    # and remove the '+' operator. But we need to be careful about what "adjacent" means
    # after previous operations.
    
    # Let me think again. The standard approach for this type of problem:
    # We can process in three passes.
    
    # Pass 1: Handle all '+'
    # We go through the expression and whenever we see a '+', we add the two numbers around it.
    # But since operations of the same kind are left to right, and we're only doing + in this pass,
    # we can just collect all numbers that are connected by + signs and sum them up.
    
    # Actually, a cleaner way: 
    # Split the expression by operators, but we need to handle the order.
    
    # Let me use a different approach:
    # Represent the expression as a list of tokens: [num, op, num, op, ..., num]
    # Then process in three phases.
    
    tokens = []
    i = 0
    n = len(s)
    while i < n:
        if s[i].isdigit():
            j = i
            while j < n and s[j].isdigit():
                j += 1
            tokens.append(int(s[i:j]))
            i = j
        else:
            tokens.append(s[i])
            i += 1
    
    # Now tokens is like [num, op, num, op, ..., num]
    # Phase 1: Process all '+'
    # We'll create a new list, going through tokens.
    # When we encounter a '+', we add the current accumulated value with the next number.
    
    # Let's use a stack-like approach or just build a new list.
    
    # For phase 1 (+):
    # Go through tokens. Keep a current number. When we see '+', add the next number to current.
    # When we see '*' or '-', push current and the operator, then start new current.
    
    # Actually, let me think more carefully.
    
    # After phase 1, all '+' are resolved. The expression becomes a sequence of numbers and only * and - operators.
    # After phase 2, all '*' are resolved. The expression becomes a sequence of numbers and only - operators.
    # After phase 3, all '-' are resolved. We get the final answer.
    
    # Let's implement this step by step.
    
    # Phase 1: Resolve all '+'
    # tokens: [n0, op0, n1, op1, n2, ..., op_{k-1}, nk]
    # We want to produce a new list where all '+' have been applied.
    
    new_tokens = []
    i = 0
    while i < len(tokens):
        if isinstance(tokens[i], int):
            # Start with this number
            current = tokens[i]
            i += 1
            # While the next operator is '+', keep adding
            while i < len(tokens) and tokens[i] == '+':
                # tokens[i] is '+', tokens[i+1] is a number
                current += tokens[i + 1]
                i += 2
            new_tokens.append(current)
            # Now if i < len(tokens), tokens[i] is either '*' or '-'
            if i < len(tokens):
                new_tokens.append(tokens[i])
                i += 1
        else:
            # This shouldn't happen at the start of an iteration if we're careful
            i += 1
    
    # Phase 2: Resolve all '*'
    tokens2 = new_tokens
    new_tokens2 = []
    i = 0
    while i < len(tokens2):
        if isinstance(tokens2[i], int):
            current = tokens2[i]
            i += 1
            while i < len(tokens2) and tokens2[i] == '*':
                current *= tokens2[i + 1]
                i += 2
            new_tokens2.append(current)
            if i < len(tokens2):
                new_tokens2.append(tokens2[i])
                i += 1
        else:
            i += 1
    
    # Phase 3: Resolve all '-'
    tokens3 = new_tokens2
    result = tokens3[0]
    i = 1
    while i < len(tokens3):
        # tokens3[i] should be '-', tokens3[i+1] should be a number
        if tokens3[i] == '-':
            result -= tokens3[i + 1]
            i += 2
        else:
            i += 1
    
    print(result)

solve()
