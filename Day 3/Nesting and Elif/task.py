english_score = int(input("what is your english score"))
math_score = int(input("What is your math score"))

if english_score >=90:
    if math_score >= 90:
        print("you are good at everything")
    else:
        print("you are good at english")
if math_score >=90:
    print("you are good at math")
