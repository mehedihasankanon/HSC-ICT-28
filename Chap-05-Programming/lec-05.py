""" 

    You are given the list of top scorers of a number of exams
    and you are given the list of the examinees

    find the score of the examinee that scored the highest

    example:
    top=['noor','shizan','noor','siyam','shizan','shizan']
    students=['noor','shizan','siyam','alex']

    top_scorer_score=3
"""

# given -> all students -> list
# highest_score > 0
# let highest_score = 0
# for all student in students -> score = top.count(student)
# jodi score > highest_score -> update score 

top = [
            "siyam", "noor", "shizan", "siyam", "alex",
            "noor", "maya", "siyam", "shizan", "noor",
            "siyam", "tina", "maya", "noor", "siyam",
            "shizan", "alex", "maya", "noor", "siyam",
        ]

students = ["noor", "shizan", "siyam", "alex", "tina", "omar", "maya"]


highest_score = 0
for student in students:
    score = top.count(student)
    
    if score > highest_score:
        highest_score = score
    print(f'student={student},score={score}')

print(f'highest_score={highest_score}')

