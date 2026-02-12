names = [name for name in ["Ivan", "Alexa", "Mariia", "Justin"]]
nameDict = {name: len(name) for name in names}
nameDict = dict(sorted(nameDict.items(), key=lambda item: item[1]))

for key, value in nameDict.items():
    print(f"{key}: {value}")