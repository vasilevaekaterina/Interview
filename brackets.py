from hw_stack import Stack


def check_brackets(brackets_string):
    stack = Stack()
    opening_brackets = {'(', '[', '{'}
    closing_to_opening = {')': '(', ']': '[', '}': '{'}

    for char in brackets_string:
        if char in opening_brackets:
            stack.push(char)
        elif char in closing_to_opening:
            if stack.is_empty() or stack.peek() != closing_to_opening[char]:
                return "Несбалансированно"
            stack.pop()
        else:
            continue

    if stack.is_empty():
        return "Сбалансированно"
    else:
        return "Несбалансированно"


test_cases = [
    ("((([{}])))", "Сбалансированно"),
    ("[([])((([[[]]])))]{()}", "Сбалансированно"),
    ("{[()]}", "Сбалансированно"),
    ("}{", "Несбалансированно"),
    ("{{[(])]}}", "Несбалансированно"),
    ("[[{())}]", "Несбалансированно")
]

for test_case, expected_result in test_cases:
    result = check_brackets(test_case)
    print(f"Входная строка: {test_case}, Результат: {result}")
    assert result == expected_result, f"Тест '{test_case}' провалился."


check_brackets("((([{}])))")      # Вернет: "Сбалансированно"
check_brackets("[([])((([[[]]])))]{()}")  # Вернет: "Сбалансированно"
check_brackets("{[()]}")          # Вернет: "Сбалансированно"
check_brackets("}{")              # Вернет: "Несбалансированно"
check_brackets("{{[(])]}")        # Вернет: "Несбалансированно"
check_brackets("[[{())}]")        # Вернет: "Несбалансированно"
