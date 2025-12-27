# import re
# import nltk
# from nltk.tokenize import sent_tokenize
# from collections import defaultdict

# # Ensure punkt is downloaded
# nltk.download('punkt')

# # Step 1: Load the corpus
# with open("corpus.txt", "r", encoding="utf-8") as f:
#     corpus_text = f.read()

# # Step 2: Break into sentences
# sentences = sent_tokenize(corpus_text)

# # Step 3: Basic Keyword Indexing
# keyword_index = defaultdict(list)

# for idx, sentence in enumerate(sentences):
#     words = re.findall(r"\b[a-zA-Z]+\b", sentence.lower())
#     for w in words:
#         keyword_index[w].append(idx)

# # Step 4: Matching function
# def get_best_match(query):
#     query_words = re.findall(r"\b[a-zA-Z]+\b", query.lower())
#     score_map = defaultdict(int)

#     for qw in query_words:
#         if qw in keyword_index:
#             for sentence_id in keyword_index[qw]:
#                 score_map[sentence_id] += 1

#     if not score_map:
#         return "Sorry, I could not find relevant information."

#     best_sentence_id = max(score_map, key=score_map.get)
#     return sentences[best_sentence_id]

# # Step 5: Chat Interface
# def chatbot():
#     print("VIT Chatbot (Keyword-Based)")
#     print("Type 'exit' to quit.\n")

#     while True:
#         query = input("You: ")
#         if query.lower() == "exit":
#             break

#         response = get_best_match(query)
#         print("Bot:", response)

# # Run chatbot
# # chatbot()
# import re
# import json
# import nltk
# from nltk.tokenize import sent_tokenize
# from collections import defaultdict

# # Ensure punkt is downloaded
# nltk.download('punkt')

# # Step 1: Load the corpus.json
# with open("corpus.json", "r", encoding="utf-8") as f:
#     data = json.load(f)

# # Convert all page text into one big corpus string
# corpus_text = "\n".join(data.values())

# # Step 2: Break into sentences
# sentences = sent_tokenize(corpus_text)

# # Step 3: Basic Keyword Indexing
# keyword_index = defaultdict(list)

# for idx, sentence in enumerate(sentences):
#     words = re.findall(r"\b[a-zA-Z]+\b", sentence.lower())
#     for w in words:
#         keyword_index[w].append(idx)

# # Step 4: Matching function
# def get_best_match(query):
#     query_words = re.findall(r"\b[a-zA-Z]+\b", query.lower())
#     score_map = defaultdict(int)

#     for qw in query_words:
#         if qw in keyword_index:
#             for sentence_id in keyword_index[qw]:
#                 score_map[sentence_id] += 1

#     if not score_map:
#         return "Sorry, I could not find relevant information."

#     best_sentence_id = max(score_map, key=score_map.get)
#     return sentences[best_sentence_id]

# # Step 5: Chat Interface
# def chatbot():
#     print("VIT Chatbot (Keyword-Based)")
#     print("Type 'exit' to quit.\n")

#     while True:
#         query = input("You: ")
#         if query.lower() == "exit":
#             break

#         response = get_best_match(query)
#         print("Bot:", response)

# # chatbot()
# import re
# import json
# import nltk
# from nltk.tokenize import sent_tokenize
# from collections import defaultdict

# # Ensure punkt is downloaded
# nltk.download('punkt')
# nltk.download('punkt_tab')


# # Step 1: Load the corpus.json (LIST format)
# with open("corpus.json", "r", encoding="utf-8") as f:
#     data = json.load(f)

# # Detect JSON format
# corpus_text = ""

# if isinstance(data, list):
#     # Expecting: [{ "url": "...", "text": "..." }, ...]
#     for item in data:
#         if "text" in item:
#             corpus_text += item["text"] + "\n"
#         else:
#             corpus_text += str(item) + "\n"
# elif isinstance(data, dict):
#     # Expecting: { "url1": "text1", "url2": "text2" }
#     corpus_text = "\n".join(data.values())
# else:
#     raise ValueError("Unsupported JSON format.")

# # Step 2: Break into sentences
# sentences = sent_tokenize(corpus_text)

# # Step 3: Basic Keyword Indexing
# keyword_index = defaultdict(list)

# for idx, sentence in enumerate(sentences):
#     words = re.findall(r"\b[a-zA-Z]+\b", sentence.lower())
#     for w in words:
#         keyword_index[w].append(idx)

# # Step 4: Matching function
# def get_best_match(query):
#     query_words = re.findall(r"\b[a-zA-Z]+\b", query.lower())
#     score_map = defaultdict(int)

#     for qw in query_words:
#         if qw in keyword_index:
#             for sentence_id in keyword_index[qw]:
#                 score_map[sentence_id] += 1

#     if not score_map:
#         return "Sorry, I could not find relevant information."

#     best_sentence_id = max(score_map, key=score_map.get)
#     return sentences[best_sentence_id]

# # Step 5: Chat Interface
# def chatbot():
#     print("VIT Chatbot (Keyword-Based)")
#     print("Type 'exit' to quit.\n")

#     while True:
#         query = input("You: ")
#         if query.lower() == "exit":
#             break

#         response = get_best_match(query)
#         print("Bot:", response)

# # chatbot()
# import re
# import nltk
# from nltk.tokenize import sent_tokenize
# from collections import defaultdict

# nltk.download('punkt')
# nltk.download('punkt_tab')

# # Step 1: Load Corpus
# with open("corpus.json", "r", encoding="utf-8") as f:
#     corpus_text = f.read()

# # Step 2: Break into sentences
# sentences = sent_tokenize(corpus_text)

# # Step 3: Build keyword index
# keyword_index = defaultdict(list)

# for idx, sentence in enumerate(sentences):
#     words = re.findall(r"\b[a-zA-Z]+\b", sentence.lower())
#     for w in words:
#         keyword_index[w].append(idx)

# # Step 4: Improved Matching Function
# def get_best_matches(query, top_k=3):
#     query_words = re.findall(r"\b[a-zA-Z]+\b", query.lower())
#     score_map = defaultdict(int)

#     for qw in query_words:
#         if qw in keyword_index:
#             for sentence_id in keyword_index[qw]:
#                 score_map[sentence_id] += 1

#     if not score_map:
#         return ["Sorry, I could not find relevant information."]

#     # Sort sentences by score
#     sorted_sentences = sorted(score_map.items(), key=lambda x: x[1], reverse=True)
    
#     best_ids = [sid for sid, score in sorted_sentences[:top_k]]

#     # Return cleaned output
#     return [sentences[sid] for sid in best_ids]

# # Step 5: Chat Interface
# def chatbot():
#     print("VIT Smart Chatbot (Ranked Retrieval)")
#     print("Type 'exit' to quit.\n")

#     while True:
#         query = input("You: ")
#         if query.lower() == "exit":
#             break

#         results = get_best_matches(query)

#         print("\nTop Results:\n")
#         for idx, res in enumerate(results, 1):
#             print(f"{idx}. {res}\n")

# # Run chatbot
# # chatbot()
import re
import nltk
from nltk.tokenize import sent_tokenize
from nltk.corpus import wordnet
from collections import defaultdict

# Download required NLTK resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Step 1: Load Corpus
with open("corpus.json", "r", encoding="utf-8") as f:
    corpus_text = f.read()

# Step 2: Break into sentences
sentences = sent_tokenize(corpus_text)

# Step 3: Build keyword index
keyword_index = defaultdict(list)

for idx, sentence in enumerate(sentences):
    words = re.findall(r"\b[a-zA-Z]+\b", sentence.lower())
    for w in words:
        keyword_index[w].append(idx)

# Step 4: Synonym extraction
def get_synonyms(word):
    syns = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            syns.add(lemma.name().lower())
    return syns

def expand_query_with_synonyms(query_words):
    expanded = set(query_words)
    for w in query_words:
        expanded.update(get_synonyms(w))
    return list(expanded)

# Step 5: Smart Ranked Matching
def get_best_matches(query, top_k=3):
    query_words = re.findall(r"\b[a-zA-Z]+\b", query.lower())
    
    # Expand query via synonyms
    expanded_query = expand_query_with_synonyms(query_words)

    score_map = defaultdict(int)

    # Score sentences
    for qw in expanded_query:
        if qw in keyword_index:
            for sentence_id in keyword_index[qw]:
                score_map[sentence_id] += 1

    if not score_map:
        return ["Sorry, I could not find relevant information."]

    # Sort by highest score
    sorted_sentences = sorted(score_map.items(), key=lambda x: x[1], reverse=True)

    # Pick top responses
    best_ids = [sid for sid, score in sorted_sentences[:top_k]]

    return [sentences[sid] for sid in best_ids]

# Step 6: Chat Interface (CLI Mode)
def chatbot():
    print("VIT Smart Chatbot (Synonym + Ranked Retrieval)")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break

        results = get_best_matches(query)

        print("\nTop Results:\n")
        for idx, res in enumerate(results, 1):
            print(f"{idx}. {res}\n")

# Run chatbot (uncomment if needed)
# chatbot()

