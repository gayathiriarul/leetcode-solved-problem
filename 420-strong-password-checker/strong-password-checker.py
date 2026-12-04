class Solution:
    def strongPasswordChecker(self, password: str) -> int:

        n = len(password)

        lower = any(c.islower() for c in password)
        upper = any(c.isupper() for c in password)
        digit = any(c.isdigit() for c in password)

        missing = 3 - (lower + upper + digit)

        changes = 0
        replace = 0
        one = 0
        two = 0

        i = 0

        while i < n:

            j = i

            while j < n and password[j] == password[i]:
                j += 1

            length = j - i

            if length >= 3:
                changes += length // 3

                if length % 3 == 0:
                    one += 1
                elif length % 3 == 1:
                    two += 1

            i = j

        if n < 6:
            return max(missing, 6 - n)

        elif n <= 20:
            return max(missing, changes)

        else:
            delete = n - 20

            use = min(delete, one)
            changes -= use
            delete -= use

            use = min(delete, two * 2) // 2
            changes -= use
            delete -= use * 2

            use = delete // 3
            changes -= use

            return (n - 20) + max(missing, changes)