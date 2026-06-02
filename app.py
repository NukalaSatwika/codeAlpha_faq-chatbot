import nltk
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from faqs import faqs

# Download tokenizer
nltk.download('punkt')

# Questions and answers
questions = list(faqs.keys())
answers = list(faqs.values())

# Convert text to vectors
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

# Chatbot function
def chatbot(user_input):

    # Transform user question
    user_vector = vectorizer.transform([user_input])

    # Calculate similarity
    similarity = cosine_similarity(user_vector, question_vectors)

    # Best match index
    index = similarity.argmax()

    # Similarity score
    score = similarity[0][index]

    if score > 0.2:
        return answers[index]
    else:
        return "Sorry, I don't understand."

# Main loop
print("FAQ Chatbot Started!")
print("Type 'exit' to stop.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot ended.")
        break

    response = chatbot(user_input)

    print("Bot:", response)