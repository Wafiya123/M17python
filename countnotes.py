amount=int(input("Please enter amount for withdraw:"))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print("notes of 100 rupee are:",note1)
print("notes of 50 rupee are:",note2)
print("notes of 10 rupee are:",note3)