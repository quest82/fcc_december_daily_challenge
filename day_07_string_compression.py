def compress_string(sentence):
    compressed = set(sentence.split())

    reconstructed = [f"{word}({sentence.count(word)})" if sentence.count(word) > 1 else word for word in list(compressed)]
    




    print(reconstructed)
    

    return sentence

compress_string("yes yes yes please")