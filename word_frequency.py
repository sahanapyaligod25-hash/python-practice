# Counts how many times each word appears in a sentence
sentence = input("The cat the dog the cow and the sea with ocean").lower()
freq = {}
for x in sentence.split():
   if x in freq:
    freq[x] = freq[x] + 1
   else:
     freq[x] = 1
print(freq)
