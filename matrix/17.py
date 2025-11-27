'''17. Compute Accuracy, Error rate, Precision, Recall for following confusion
matrix ( Use formula for each)

True Positives (TPs): 1 False Positives (FPs): 1
False Negatives (FNs): 8 True Negatives (TNs): 90'''

TP, FP, FN, TN = 1, 1, 8, 90
accuracy = (TP + TN) / (TP + TN + FP + FN)
error_rate = 1 - accuracy
precision = TP / (TP + FP) if TP+FP>0 else 0
recall = TP / (TP + FN) if TP+FN>0 else 0
print(f"Accuracy={accuracy:.4f}, Error rate={error_rate:.4f}, Precision={precision:.4f}, Recall={recall:.4f}")
 