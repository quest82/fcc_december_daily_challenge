def convert_list_item(markdown):
    s = [letter for letter in markdown.strip()]
    dot_post = s.index('.')
    cut = s[:dot_post]

    for x in cut:
        if x == ' ':
            return "Invalid format"



    # print(s, dot_post, cut)

    return



print(convert_list_item("1 . invalid item"))