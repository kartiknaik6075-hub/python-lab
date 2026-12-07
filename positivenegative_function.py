def check_sign(number):
	if number > 0:
		return "Positive"
	if number < 0:
		return "Negative"
	return "Zero"
value = int(input("Enter an integer: "))
print(check_sign(value))

