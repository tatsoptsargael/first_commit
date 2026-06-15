def word_frequency(sentence):
    words = sentence.split()
    frequency = {}
    for word in words:
        frequency[word] = words.count(word)
    return frequency



sentence = "alim papa alim pretty"

print(word_frequency(sentence))