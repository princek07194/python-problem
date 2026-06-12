# light = input("light:")
# if(light =="red"):
#     print("stop")
# elif(light =="yellow"):
#     print("wait")
# elif(light =="green"):
#     print("go")
# else:
#     print("Light is broken :")
#student marks based grade
marks = int(input("marks: ")) # Convert input to an integer
if marks >= 90:
    print("A")
elif marks >= 70 and marks < 90:
    print("B")
elif marks >= 30 and marks < 70:
    print("pass")
else:
    print("fail")