def heal(alphabets):
    for key in alphabets:
        alphabets[key] += 10

alphabets = {"A":12,"B":23,"C":34,"D":45}
heal(alphabets)

for key, value in alphabets.items():
    print(key, value)