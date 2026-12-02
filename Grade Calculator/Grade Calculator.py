grade = int(input("What was your score: "))
def letter_grade(score):
  if 93 <= grade <= 100:
    return "A"
  elif 90 <= grade < 93:
    return "A-"
  elif 87 <= grade < 90:
    return "B+"
  elif 83 <= grade < 87:
    return "B"
  elif 80 <= grade < 83:
    return "B-"
  elif 77 <= grade < 80:
    return "C+"
  elif 73 <= grade < 77:
    return "C"
  elif 70 <= grade < 73:
    return "C-"
  elif 67 <= grade < 70:
    return "D+"
  elif 63 <= grade < 67:
    return "D"
  elif 60 <= grade < 63:
    return "D-"
  else:
    grade < 60
    return "F"
print(" ")
print("For a score like that, your grade is a " + letter_grade(grade) + "!")