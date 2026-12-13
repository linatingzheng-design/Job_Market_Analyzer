from transformers import AutoTokenizer

# distilbert-base-uncased
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")

# sentences to be tokenized
from load_corpus import documents
sentences = [
    documents[0].split("\n")[0] + ".",
    documents[1].split("\n")[0] + ".",
    "Senior Machine Learning Engineer with PyTorch experience.",
]

for sentence in sentences:
    # number of words
    nb_words = len(sentence.split())

    
    tokens = tokenizer.tokenize(sentence)

    #Token IDs including special tokens (101 = [CLS], 102 = [SEP])
    ids = tokenizer.encode(sentence)

    print(f"'{sentence}'")
    print(f"{nb_words} words -> {len(tokens)} tokens: {tokens}")
    print(f"ids: {ids}")
    print(f"Vocabulary size: {tokenizer.vocab_size}")
    print()