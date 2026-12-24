Question= """OMG!!! I luv IIT (BHU) <3. The labs are sooo busy during Codefest!!! 🤖💻 After class, everyone rushes to Limbdi Corner for chai and samosas ☕😋. BTW, the project demo isn’t ready yet... but the team says it’s “almost done”!!! 😅 Students share notes, debug code, and send updates from the hostel at 2 AM!!! #IITBHU #Codefest27. Some messages are clear; others are FULL of typos, slangggg, emojis 😂😂, and random CAPS. The team processes MILLIONS of words @ speed—but one messy sentence can confuse the model!!! So clean the text, count the clues, and save the demo!!! 🚀✨"""

import nltk
import string
from collections import Counter
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)
nltk.download('stopwords', quiet=True)
Question= Question.lower()
point2= []
lemmas=[]
for w in Question.split():
    if w[0] != '#':
        w="".join(ch for ch in w if ch.isalnum() )
        if w != '':
            point2.append(w)
    else:
        lemmas.append(lemmatizer.lemmatize(w[1::]))
for w in point2:
    lemmas.append(lemmatizer.lemmatize(w)) 
stop_words = set(stopwords.words("english"))
filtered = [word for word in lemmas if word not in stop_words]
word_list= Counter(w for w in filtered)
print(dict(word_list))
