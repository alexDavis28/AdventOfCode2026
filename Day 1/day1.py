# Part 1
import math

with open("input.txt", "r") as f:
    nums = [int(i) for i in f.read().splitlines()]
    uniq = set(nums)
    counts = [(i, nums.count(i)) for i in uniq]
    top = [i[0] for i in sorted(counts, key= lambda x: x[1], reverse=True)[:3]]
    print(math.prod(top))

# Part 2
with open("input.txt", "r") as f:
    nums = [int(i) for i in f.read().splitlines()]
    uniq = set(nums)
    counts = [(i, nums.count(i)) for i in uniq]
    top = [i[0] for i in sorted(counts, key= lambda x: x[1], reverse=False)[:3]]
    print(math.prod(top))
