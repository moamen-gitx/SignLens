import math
import json
import matplotlib.pyplot as plt     



WORDS = ["I LOVE U", "YES", "HELLO", "THANK U", "NO"]
FEATURE_COUNT = 15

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
    return " ".join(w for w,t in words)



def append_word_to_sentence(words, word, now):
    words.append((word, now)) #بتضيف الكلمه مع وقت اضافتها 
    return words



def remove_old_words(words, now, max_age_s=10):
        """ الداله ده بتمسح اول كلمه اتكتب بعد 10 ثواني من وقت كتابتها  """
        while words and (now - words[0][1]) > max_age_s:
            words.pop(0)  # بتحذف اول كلمه اتكتبت من الجمله لو عدت 10 ثواني
        return words



def add_sample(dataset, label, features):
    if label not in WORDS:     #لو الاسم مش موجود في القائمه بتاعه الكلمات هيرجع القائمه زي ما هي
        return dataset
    if len(features) != FEATURE_COUNT: #لو الطول مش 15 هيترفض
        return dataset
    for value in features:
        if not isinstance(value, (int, float)):
            return dataset
    dataset.setdefault(label, []).append(features)
    #من غير setdefault كان أول عيّنة لأي إشارة هتطلّع KeyError
    return dataset



def save_dataset(dataset, filename):
    """
    بكتب ال dataset في ملف بصيغه JSON 
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(dataset, file)
        return True
    except OSError:
        return False



def load_dataset(filename):
    """
    بقرأ ال dataset من ملف بصيغه JSON 
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            date = json.load(file)
    except FileNotFoundError:
        return ({}, "FileNotFoundError: " + filename)
    except (json.JSONDecodeError, OSError):
        return ({}, "JSONDecodeError: " + filename)
    if not isinstance(date, dict):
        return ({}, "notDictError: " + filename)
    return (date, "")



def validate_dataset(dataset, labels, min_samples):
    
    counts ={}
    missing = []
    too_few = []
    for label in labels:
        counts[label] = len(dataset.get(label, []))
        if counts[label] == 0:
            missing.append(label)
        elif counts[label] < min_samples:
            too_few.append(label)
    return {"counts": counts, "missing": missing, "too_few": too_few}



def decide_sign(shape_label, motion, rules): # أسأل مؤمن هشوفه هيسمي العينات ايه قبل ما اسلمه 
    r = dict(DEFAULT_RULES)  #ابدأ بنسخه من القيم الافتراضيه
    r.update(rules)          #وغطي عليهم من sittings
    
    dx =abs(motion.get("dx", 0.0)) #حركه يمين او شمال
    dy =motion.get("dy", 0.0)      #فوق او تحت
    dz =motion.get("dz", 0.0)      #لقدام
    reversals = motion.get("reversals", 0)  #عدد التغييرات في الاتجاه
    gap_change = motion.get("gap_change", 0.0)  #تغير فجوه في الحركه
    total_move = math.sqrt(dx**2 + dy**2 + dz**2)  #المسافه الكليه للحركه
    
    if shape_label == "ILY" and total_move < r["still_max"]:
        return "I LOVE U"
    if shape_label == "FIST" and reversals >= r["reversals_min"]:
        return "YES"
    if shape_label == "FLAT":
        if dx >= r["side_min"]:
            return "HELLO"
        if dz >= r["forward_min"] and dy >= r["down_min"]:
            return "THANK U"
    if shape_label == "BEAK" and gap_change >= r["gap_close_min"]:
        return "NO"
    return "NONE"



def build_confusion_matrix(true_labels, pred_labels, label_list):
    size = len(label_list)
    matrix = []
    for _ in range(size):                    
        matrix.append([0] * size)

    for i in range(len(true_labels)):
        true = true_labels[i]
        pred = pred_labels[i]
        if true in label_list and pred in label_list:       # تجاهل UNKNOWN وأمثالها
            row = label_list.index(true)       # رقم الصف
            col = label_list.index(pred)       # رقم العمود
            matrix[row][col] += 1              # زوّد خانة واحدة
    return matrix



def evaluate_accuracy(train, test, settings):
    """
    بتشغّل الـ k-NN على عيّنات الاختبار وتحسب الدقة.
    المخرج: dictionary فيه overall, per_word, rejected, matrix, labels
    """
    k = settings.get("k", 3)
    max_distance = settings.get("max_distance", 1.0)
    min_margin = settings.get("min_margin", 0.0)

    # 1) صنّف كل عيّنة اختبار، واحفظ الحقيقي والمتوقع
    true_labels = []
    pred_labels = []
    for label, samples in test.items():
        for features in samples:
            pred, confidence = classify_shape_knn(features, train, k, max_distance, min_margin)
            true_labels.append(label)
            pred_labels.append(pred)

    # 2) عدّ الصح الإجمالي
    labels = list(test.keys())
    total = len(true_labels)
    correct = 0
    for i in range(total):
        if true_labels[i] == pred_labels[i]:
            correct += 1

    # 3) الدقة لكل إشارة
    per_word = {}
    for label in labels:
        n = true_labels.count(label)           # كام عيّنة اختبار للإشارة دي
        hits = 0
        for i in range(total):
            if true_labels[i] == label and pred_labels[i] == label:
                hits += 1
        per_word[label] = hits / n if n > 0 else 0.0

    return {"overall": correct / total if total > 0 else 0.0,
            "per_word": per_word,
            "rejected": pred_labels.count("UNKNOWN") + pred_labels.count("UNCERTAIN"),
            "matrix": build_confusion_matrix(true_labels, pred_labels, labels),
            "labels": labels}



def plot_confusion_matrix(matrix, labels):
    """بترسم الـ confusion matrix كمربعات ملونة وبترجّع الـ figure."""
    fig, ax = plt.subplots()
    if matrix:                                         # لو مفيش بيانات بنرجّع رسمة فاضية
        ax.imshow(matrix, cmap="Blues")                # الأرقام الأكبر = لون أغمق
        ax.set_xticks(range(len(labels)), labels)      # أسماء الإشارات تحت
        ax.set_yticks(range(len(labels)), labels)      # وعلى الجنب
        ax.set_xlabel("Predicted")
        ax.set_ylabel("True")
        for row in range(len(labels)):                 # اكتب الرقم جوه كل مربع
            for col in range(len(labels)):
                ax.text(col, row, matrix[row][col], ha="center", va="center")
    return fig



def split_train_test(dataset, test_ratio):
    step = round(1 / test_ratio)               # 0.2 ← 5، يعني كل عيّنة خامسة
    train = {}
    test = {}
    for label, samples in dataset.items():
        train[label] = []
        test[label] = []
        for i, sample in enumerate(samples):
            if (i + 1) % step == 0:            # العيّنة رقم 5 و10 و15...
                test[label].append(sample)
            else:
                train[label].append(sample)
    return (train, test)