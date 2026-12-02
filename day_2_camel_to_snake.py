def to_snake(camel):
    answer = []
    for letter in list(camel):
        if letter.isupper():
            print(letter)
            answer.append(f"_{letter.lower()}")
        else:
            answer.append(letter)

    return "".join(answer)

to_snake('camelCase')