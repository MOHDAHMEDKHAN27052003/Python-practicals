TP, FP, TN, FN = 40, 10, 45, 5

accuracy  = (TP + TN) / (TP + TN + FP + FN)
precision = TP / (TP + FP)
recall    = TP / (TP + FN)
f1        = 2 * precision * recall / (precision + recall)

print("Accuracy:",  round(accuracy, 3))
print("Precision:", round(precision, 3))
print("Recall:",    round(recall, 3))
print("F1 score:",  round(f1, 3))