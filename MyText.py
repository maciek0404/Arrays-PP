def number_of_words(text):
    words = text.split()
    return len(words)
    
def words_from_longest(text):
    words = text.split()
    return sorted(words, key=lambda w: len(w), reverse=True)

def words_alphabetically(text):
    words = text.split()
    return sorted(words, key=str.lower)
       
text = "An apple a day keeps the doctor away"
print("Text:", text)
print("Number of words:", number_of_words(text))
print("Words from the longest:", ", ".join(words_from_longest(text)))
print("Words ordered alphabetically:", ", ".join(words_alphabetically(text)))
