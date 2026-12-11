def convert_list_item(markdown):
    s = [letter for letter in markdown.strip()]
    dot_post = s.index('.')
    
    cut = s[:dot_post]

    if not any(x.isdigit() for x in cut):
        return "Invalid format"

    for x in cut:
        if x == ' ':
            return "Invalid format"
        if x.isdigit():
            if int(x) < 1:
                return "Invalid format"

    item = s[dot_post+1: ]
    cleaned_item_str = "".join(item).strip()


    return f"<li>{cleaned_item_str}</li>"



print(convert_list_item("0. My item"))