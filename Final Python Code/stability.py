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



def append_word_to_sentence(words, word, now):
    words.append((word, now)) #بتضيف الكلمه مع وقت اضافتها 
    return words



def build_sentence_text(words):
    return " ".join(w for w,t in words)



def remove_old_words(words, now, max_age_s=10):
        """ الداله ده بتمسح اول كلمه اتكتب بعد 10 ثواني من وقت كتابتها  """
        while words and (now - words[0][1]) > max_age_s:
            words.pop(0)  # بتحذف اول كلمه اتكتبت من الجمله لو عدت 10 ثواني
        return words