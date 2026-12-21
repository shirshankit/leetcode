class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        read = write = 0

        while read < n:
            ch = chars[read]
            start = read
            read += 1
            while read < n and chars[read] == ch:
                read += 1

            chars[write] = ch
            write += 1
            count = read - start
            if count > 1:
                if count < 10:
                    chars[write] = chr(48 + count)
                    write += 1
                else:
                    d_start = write
                    while count:
                        count, rem = divmod(count, 10)
                        chars[write] = chr(48 + rem)
                        write += 1
                    l, r = d_start, write - 1
                    while l < r:
                        chars[l], chars[r] = chars[r], chars[l]
                        l += 1
                        r -= 1

        return write