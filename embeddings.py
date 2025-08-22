from gensim.models import Word2Vec
import pandas as pd

def create_lexicon(seed_word, num_words):
    words = seed_word.split()
    if len(words) == 1:
        model = Word2Vec.load('embeddings_8')
    else:
        model = Word2Vec.load('embeddings_bi_grams')

    sims = model.wv.most_similar(seed_word, topn=num_words)
    df = pd.DataFrame(sims, columns=['Similar Word', 'Similarity Score'])
    df.insert(0, 'Word Number', range(1, len(df) + 1))
    return df


def create_lexicon_uni(seed_word, num_words):
    model = Word2Vec.load('embeddings_8')
    sims = model.wv.most_similar(seed_word, topn = num_words)
    df = pd.DataFrame(sims, columns=['Similar Word', 'Similarity Score'])
    df.insert(0, 'Word Number', range(1, len(df) + 1))
    return df


def create_lexicon_bi(seed_word, num_words):
    model = Word2Vec.load('embeddings_bi_grams')
    sims = model.wv.most_similar(seed_word, topn = num_words)
    df = pd.DataFrame(sims, columns=['Similar Word', 'Similarity Score'])
    df.insert(0, 'Word Number', range(1, len(df) + 1))
    return df
