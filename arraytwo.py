import sys

if len(sys.argv) < 2:
    print("Usage: python scores.py <score1> <score2> <score3> ...")
    sys.exit()

# Convert input arguments to integers
scores = [int(x) for x in sys.argv[1:]]

# Core functionality (master branch)
total = sum(scores)
average = total / len(scores)

# Additional functionality (local branch)
maximum = max(scores)
minimum = min(scores)

print("Sum of scores:", total)
print("Average of scores:", average)
print("Maximum score:", maximum)
print("Minimum score:", minimum)
