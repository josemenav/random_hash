import random
import string

def generate_random_hash(length=32):
	return ''.join(random.choices(string.hexdigits.lower(), k=length))

def main():
	for i in range(1000):
		h = generate_random_hash()
		if h.startswith('00'):
			print(f"Hash found after {i+1} tries: {h}")
			print("PASS")
			return
	print("No hash starting with two zeros was found in 1000 tries.")
	print("FAIL")

if __name__ == "__main__":
	main()
