def to_snake(camel):
    answer = [f"_{letter.lower()}"  if letter.isupper() else letter for letter in list(camel)]
    # for letter in list(camel):
    #     if letter.isupper():
    #         print(letter)
    #         answer.append(f"_{letter.lower()}")
    #     else:
    #         answer.append(letter)

    return "".join(answer)

print(to_snake('camelCase'))