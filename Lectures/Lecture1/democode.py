text="Ｕｎｉｃｏｄｅ! 🅤🅝🅘🅒🅞🅓🅔‽ 🇺‌🇳‌🇮‌🇨‌🇴‌🇩‌🇪! 😄 The very name strikes fear and awe into the hearts of programmers worldwide. We all know we ought to “support Unicode” in our software (whatever that means—like using wchar_t for all the strings, right?). But Unicode can be abstruse, and diving into the thousand-page Unicode Standard plus its dozens of supplementary annexes, reports, and notes can be more than a little intimidating. I don’t blame programmers for still finding the whole thing mysterious, even 30 years after Unicode’s inception."
tokens= text.encode("utf-8")
print("---------------")
print(f"len of text: {len(text)}")
print("---------------")
print(f"len of text: {len(tokens)}")

def get_stats(ids):  # ids means id sequence here!
    counts={}
    for pair in zip(ids, ids[1:]):
        counts[pair] = counts.get(pair, 0) + 1
    return counts

stats = get_stats(tokens)
print(stats)

def merge(ids, pair, idx):
    newids=[]
    i = 0
    while i < len(ids):
        if i < len(ids) -1 and ids[i] == pair[0] and ids[i+1] == pair[1]:
            newids.append(idx)
            i = i + 2
        else:
            newids.append(ids[i])
            i = i + 1
    return newids

vocab_size = 276 
num_iters= vocab_size -256
ids = list(tokens)

merges={} # (int, int) --> int
for i in range(num_iters):
    stats = get_stats(ids)
    pair = max(stats, key=stats.get)
    idx = 256 + i
    print(f"merging pair {pair} into a new token {idx}")
    ids = merge(ids, pair, idx)
    merges[pair] = idx 

# def encode(string, vocab_size):
#     tokens = string.encode("utf-8")
#     ids=  list(tokens)
#     num_iters = vocab_size - 256
#     merges={}
#     for i in range(num_iters):
#         idx = 256 + i 
#         stats = get_stats(ids)
#         pair = max(stats, key=stats.get)
#         ids =merge(ids, pair, idx)
#         print(f"merge pair {pair} into a new token {idx}")
    
#     return ids, merges

vocab ={idx: bytes([idx]) for idx in range(256)}
for (p0, p1), idx in merges.item():
    vocab[idx] = vocab[p0] + vocab[p1]

def decode(ids): 
    # newstring=""
    # for id in ids: 
    #     newstring = newstring+vocab[id]
    tokens = b"".join(vocab[idx] for idx in ids)
    text = tokens.decode("utf-8", errors="replace")
    return text 


def encode(text):
    tokens = text.encode("utf-8")
    while len(tokens) >= 2:
        stats = get_stats(tokens)
        pair = min(stats, lambda p: merges.get(p, float("inf")))
        if pair not in merge:
            break
        idx = merge[pair]
        tokens = merge(tokens, pair, idx)
    return tokens

# Test: encode + decode : Get the original string 