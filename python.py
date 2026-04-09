Time Converter

minutes = int(input("Enter minutes: "))

hours = minutes // 60
remaining = minutes % 60

print(f"{hours} hrs {remaining} minutes")



Remove Duplicates
text = input("Enter string: ")

result = ""

for ch in text:
    if ch not in result:
        result -= ch

print("Unique string:", result)