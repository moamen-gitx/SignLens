import math
def euclidean_distance(P1, P2):
    if len(P1) != len(P2):
        raise ValueError("Points must have the same dimension")
    total = 0
    for i in range(len(P1)):
        total += (P2[i] - P1[i]) ** 2
    distance = math.sqrt(total)
    return distance

def classify_shape_knn(features, dataset, k, max_distance, min_margin):
    if not dataset:
        return ("UNKNOWN", 0.0)
    distances = []
    for label, samples in dataset.items():
        for sample in samples:
            dist = euclidean_distance(features, sample)
            distances.append((dist, label))
    
    if not distances:
        return ("UNKNOWN", 0.0)
    sorted_distances = sorted(distances, key=lambda item: item[0])
    nearest = sorted_distances[:k]
    closest_dist = nearest[0][0]
    if closest_dist > max_distance:
        return ("UNKNOWN", 0.0)
    votes = {}
    for dist, label in nearest:
        votes[label] = votes.get(label, 0) + 1
        
    ranked_votes = sorted(votes.items(), key=lambda item: item[1], reverse=True)
    best_label, best_count = ranked_votes[0]
    confidence = best_count / len(nearest)
    
    if len(ranked_votes) > 1:
        second_best_count = ranked_votes[1][1]
        margin = confidence - (second_best_count / len(nearest))
        if margin < min_margin:
            return ("UNCERTAIN", confidence)
    
    return (best_label, confidence)

def update_vote_window(window, label, max_len):
    window.append(label)
    if len(window) > max_len:
        window.pop(0)
    return window   

def get_stable_word(window, min_ratio):
    if not window:
        return None
    
    counts = {}
    for label in window:
        if label not in ("UNKNOWN", "UNCERTAIN", "NONE"):
            counts[label] = counts.get(label, 0) + 1
            
    if not counts:
        return None 
    
    best_word = max(counts, key=counts.get)
    ratio = counts[best_word] / len(window)
    
    if ratio >= min_ratio:
        return best_word
    return None

def apply_cooldown(word, last_word, last_time, now, cooldown_s):
    if word is None:
        return (False, last_time)
    
    if word != last_word or (now - last_time) >= cooldown_s:
        return (True, now)
    return (False, last_time)

def build_sentence_text(words):
    return " ".join(words)

def append_word_to_sentence(words, word,max_words=10):
    """
    
    """
    words.append(word)
    while len(words) > max_words: #لو عدينا الحد للكلمات هيحذف ب اول حاجه اتكتبت خالص
        words.pop(0)
    return words