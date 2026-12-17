class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        it = iter(nums)
        prev2 = next(it)
        prev1 = next(it)

        run_i2 = 1
        d_i2 = 0
        run_i1 = 2
        d_i1 = prev1 - prev2

        cont_len = 0
        just_len = 0
        just_diff = 0

        max_run = 2
        ans = 3

        for x in it:
            d = x - prev1

            # 1. Extend unmodified arithmetic run ending at current element
            if d == d_i1:
                new_run = run_i1 + 1
                if new_run > max_run:
                    max_run = new_run
            else:
                new_run = 2

            # 2. Continue an earlier bridged subarray (replacement strictly before prev1)
            new_cont = cont_len + 1 if cont_len and d == d_i1 else 0
            if just_len and d == just_diff:
                cand = just_len + 1
                if cand > new_cont:
                    new_cont = cand
            if new_cont > ans:
                ans = new_cont

            # 3. Start a new bridged subarray by replacing prev1
            span = x - prev2
            if not (span & 1):
                jd = span >> 1
                new_just = (run_i2 if d_i2 == jd else 1) + 2
                new_just_diff = jd
                if new_just > ans:
                    ans = new_just
            else:
                new_just = 0
                new_just_diff = 0

            run_i2 = run_i1
            d_i2 = d_i1
            run_i1 = new_run
            d_i1 = d
            cont_len = new_cont
            just_len = new_just
            just_diff = new_just_diff
            prev2 = prev1
            prev1 = x

        ext = max_run + 1 if max_run < n else n
        return ext if ext > ans else ans