def powerset(target, nums):
    result = []
    cur = []

    def bt(i, total):
        if i == len(nums):
            if total == target:
                result.append(" ".join(str(x) for x in cur))
            return
        cur.append(nums[i])
        bt(i + 1, total + nums[i])
        cur.pop()
        bt(i + 1, total)

    bt(0, 0)
    return result
