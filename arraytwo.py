import sys

if len(sys.argv) < 2:
    print("Usage: python scores.py <score1> <score2> ...")
    sys.exit()

scores = [int(x) for x in sys.argv[1:]]

total = sum(scores)
average = total / len(scores)

print("Sum:", total)
print("Average:", average)
