import string


def encode(string):
    pass

def find_most_frequent_pair(string):
    pairs = {}
    for pair in zip(string, string[1:]):
        pairs[pair] = pairs.get(pair, 0) + 1
    return max(pairs, key=pairs.get)

def merge_pair(ids, pair, idx):
    for i in range(len(ids) - 1):
        if ids[i:i+2] == pair:
            ids[i] = idx
            del ids[i+1]
    return ids

def BPEencode(string, rounds):
    tokens = string.encode("utf-8")
    ids = tokens
    merge = []
    for _ in rounds: 
        pair = find_most_frequent_pair(tokens)
        merge_pair(ids, pair, idx)
        idx += 1