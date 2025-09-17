favorite_quote = input("Enter your favorite quote: \n>>>> ")

file = input("Enter the name you wish to save the file where your quote will be kept witht the .txt extension: \n>>>> ")

with open(file, "w") as f:
	f.write(favorite_quote)
with open(file) as f:
	print(f.read())


