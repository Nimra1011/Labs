import numpy as np
confidence_scores = np.array([
    0.94, 0.79, -0.10, 0.88, 1.20, 0.63, 0.81
])
valid_mark=(confidence_scores >= 0) & (confidence_scores <= 1)
print("Valid Scores:", confidence_scores[valid_mark])
print("Valid Mark: ", valid_mark)
print("Count Invalid Scores:", np.sum(~valid_mark))
print("Count Valid Scores:", np.sum(valid_mark))

#Part B
confidence = 0.80
validation=confidence_scores[valid_mark]
review_labels=np.where(validation<confidence,"Review","Accepted")
print("Confidence Scores:", validation)
print("Review Labels:", review_labels)

#Part C
print("Validation Mean: ", np.mean(validation))
Count_Accepted = np.sum(review_labels == "Accepted")
print("Count Accepted: ", Count_Accepted)
print("Count Review: ", np.sum(review_labels == "Review"))
print("Mean Accepted: ", Count_Accepted / len(validation))