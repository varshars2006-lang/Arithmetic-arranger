

def arithmetic_arranger(problems, show_answers=False):

    
    # 1. Error Checking: Max problems
    if len(problems) > 5:
        return "Error: Too many problems."

    # Initialize lists to hold the components of the arranged output
    first_operands = []
    operators = []
    second_operands = []
    answers = []

    # 2. Iterate and Validate Problems
    for problem in problems:
        parts = problem.split()

        # Error Check: Correct format (three parts)
        if len(parts) != 3:
            return "Error: Problem format must be 'operand operator operand'."

        n1, op, n2 = parts

        # Error Check: Valid Operator
        if op not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."

        # Error Check: Digits only
        if not n1.isdigit() or not n2.isdigit():
            return "Error: Numbers must only contain digits."

        # Error Check: Max 4 digits
        if len(n1) > 4 or len(n2) > 4:
            return "Error: Numbers cannot be more than four digits."

        # Store operands and operator
        first_operands.append(n1)
        operators.append(op)
        second_operands.append(n2)

        # 3. Calculate Answer (if needed)
        if show_answers:
            if op == '+':
                result = int(n1) + int(n2)
            else: # op == '-'
                result = int(n1) - int(n2)
            answers.append(str(result))


    # 4. Format and Assemble Lines
    arranged_output = ""
    line1 = [] # Top operands
    line2 = [] # Operators and bottom operands
    line3 = [] # Dashes
    line4 = [] # Answers

    for i in range(len(problems)):
        n1 = first_operands[i]
        op = operators[i]
        n2 = second_operands[i]
        
        # Determine the width of the problem column
        # The width is the length of the longest operand + 2 (for operator and space)
        width = max(len(n1), len(n2)) + 2
        
        # Calculate spacing for the top operand (right-aligned)
        s1 = n1.rjust(width)
        
        # Calculate spacing for the bottom operand (right-aligned, including operator)
        # Operator + space + aligned number
        s2 = op + ' ' + n2.rjust(width - 2)
        
        # Dashes
        s3 = '-' * width
        
        # Answer line (right-aligned)
        if show_answers:
            s4 = answers[i].rjust(width)
            line4.append(s4)

        line1.append(s1)
        line2.append(s2)
        line3.append(s3)

    # 5. Join the lines with 4 spaces between each problem and a newline at the end of each line
    space = "    "
    
    arranged_output += space.join(line1)
    arranged_output += "\n"
    
    arranged_output += space.join(line2)
    arranged_output += "\n"
    
    arranged_output += space.join(line3)

    # Add the answer line if requested
    if show_answers:
        arranged_output += "\n"
        arranged_output += space.join(line4)

    return arranged_output.rstrip('\n') # rstrip to remove the trailing newline from the last line

# --- Test Case ---
print("--- Test Case 8 (Alignment check, no answers) ---")
result8 = arithmetic_arranger(["3801 - 2", "123 + 49"])
expected8 = "  3801      123\n-    2    +  49\n------    -----"
print(result8)

# --- Verification ---
print("\nVerification:")
print(f"Expected:\n{expected8!r}")
print(f"Actual:\n{result8!r}")
print(f"Matches expected: {result8 == expected8}")




