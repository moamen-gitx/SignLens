import matplotlib.pyplot as plt
from recognition import classify_shape_knn



def split_train_test(dataset, test_ratio):
    if not 0 < test_ratio < 1:
        raise ValueError("test_ratio must be between 0 and 1")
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