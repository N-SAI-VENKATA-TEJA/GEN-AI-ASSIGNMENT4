# #sentence tokenization
# import nltk
# nltk.download('punkt_tab') # downloading the model punkt for sentence tokenization
# from nltk.tokenize import sent_tokenize #  from the tokenize module inside the nltk library, import sent_tokenize
# text="Artificial Intelligence is transforming industries. NLP is a key part of AI. Tokenization is the first NLP step."

# sentence=sent_tokenize(text)
# print(sentence)


# word tokenization

# from nltk.tokenize import word_tokenize
# text= "Artificial Intelligence is transforming industries. NLP is a key part of AI. Tokenization is the first NLP step."
# sentence=word_tokenize(text)
# print(sentence)

# stemming with porter stemmer

# from nltk.stem import PorterStemmer
# stemmer=PorterStemmer()
# words=["playing", "played", "plays", "happily", "studies"]
# stemmed_words=[stemmer.stem(word) for word in words ]
# print(stemmed_words)

# Lemmatization with wordnet

# import nltk
# nltk.download("wordnet")
# nltk.download('omw-1.4')
# from nltk.stem import WordNetLemmatizer
# lemmatizer=WordNetLemmatizer()
# words=["playing", "played", "plays", "happily", "studies"]
# lemmatized_words=[lemmatizer.lemmatize(word) for word in words]
# print(lemmatized_words)

# Stemming vs Lemmatization Comparison
# Choose any five words of your choice.

# Apply both:

# Porter Stemmer
# WordNet Lemmatizer
# Print results in the following format:

# Word: running | Stem: run | Lemma: running

# from nltk.stem import PorterStemmer
# from nltk.stem import WordNetLemmatizer
# stemmer=PorterStemmer()
# lemmatizer=WordNetLemmatizer()

# words=["playing", "played", "plays", "happily", "studies"]
# for word in words:
#     print(" Word: ", word, "|", "Stem: ", stemmer.stem(word), "|", "Lemma: ", lemmatizer.lemmatize(word) )







