def positive_sum(limit):
	"""Sum the positive integers from 1 through limit."""
	return sum(range(1, limit + 1))


def negative_sum(limit):
	"""Sum the negative integers from -limit through -1."""
	return sum(range(-limit, 0))


number = abs(int(input("Enter an integer: ")))
print("Positive sum:", positive_sum(number))
print("Negative sum:", negative_sum(number))
