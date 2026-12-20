#test_recognition.py (throwaway test)
from recognition import classify_shape_knn, decide_sign
from stability import update_vote_window, get_stable_word

toy = {"FIST": [[0, 0], [0.1, 0]], "REST": [[5, 5], [5, 5.1]]}
print(classify_shape_knn([0.05, 0], toy, 3, 2.0, 0.0))      #expected ('FIST', ...) with a confidence above 0.5
print(classify_shape_knn([50, 50], toy, 3, 2.0, 0.0))       #expected ('UNKNOWN', 0.0)
print(decide_sign("FIST", {"reversals": 3}, {}))            #expected YES
print(decide_sign("FLAT_HAND", {"dx": 0.5}, {}))            #expected HELLO
print(decide_sign("REST", {}, {}))                          #expected NONE
window = []
for label in ["HELLO", "HELLO", "NONE", "HELLO", "HELLO"]:
    window = update_vote_window(window, label, 5)
print(get_stable_word(window, 0.8))                         #expected HELLO