scores =[]

scores.append(45)
scores.append(88)
scores.append(92)
scores.append(60)
scores.append(75)

scores.remove(45)

print(f"Average: {sum(scores)/len(scores)}")
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")
scores.sort()
print(f"Sorted Scores: {scores}")

passed_scores=[]
for s in scores:
    if s>=60:
        passed_scores.append(s)

print(f"Passed Scores: {passed_scores}")

