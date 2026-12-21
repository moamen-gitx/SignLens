import math



WORDS = ["I LOVE U", "YES", "HELLO", "THANK U", "NO"]

DEFAULT_RULES = {
    "still_max": 0.15, 
    "side_min": 0.40, 
    "forward_min": 0.25,
    "down_min": 0.25,
    "reversals_min": 2,
    "gap_close_min": 0.15,
}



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



def decide_sign(shape_label, motion, rules): # أسأل مؤمن هشوفه هيسمي العينات ايه قبل ما اسلمه 
    r = dict(DEFAULT_RULES)  #ابدأ بنسخه من القيم الافتراضيه
    r.update(rules)          #وغطي عليهم من sittings
    
    dx =abs(motion.get("dx", 0.0)) #حركه يمين او شمال
    dy =motion.get("dy", 0.0)      #فوق او تحت
    dz =motion.get("dz", 0.0)      #لقدام
    reversals = motion.get("reversals", 0)  #عدد التغييرات في الاتجاه
    gap_change = motion.get("gap_change", 0.0)  #تغير فجوه في الحركه
    total_move = math.sqrt(dx**2 + dy**2 + dz**2)  #المسافه الكليه للحركه
    
    if shape_label == "I_LOVE_U" and reversals >= r["reversals_min"]:
        return "I LOVE U"
    if shape_label == "FIST" and reversals >= r["reversals_min"]:
        return "YES"
    if shape_label == "FLAT_HAND":
        if dx >= r["side_min"]:
            return "HELLO"
        if dz >= r["forward_min"] and dy >= r["down_min"]:
            return "THANK U"
    if shape_label in ("NO_OPEN", "NO_CLOSED") and gap_change >= r["gap_close_min"]:
        return "NO"
    return "NONE"
