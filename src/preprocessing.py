import re
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

ps = PorterStemmer()


def preprocess_text(text):

    review = re.sub("[^a-zA-Z]", " ", text)

    review = review.lower()

    review = review.split()

    review = [
        ps.stem(word) for word in review if not word in stopwords.words("english")
    ]

    review = " ".join(review)

    return review
