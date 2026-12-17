class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if len(b) > len(a):
            return self.addBinary(b, a)

        result = ""
        carry = False
        i_a, i_b = len(a) - 1, len(b) - 1

        while i_a >= 0 or carry:
            bit_a = (a[i_a] == "1") if i_a >= 0 else False
            bit_b = (b[i_b] == "1") if i_b >= 0 else False

            new_bit = bit_a ^ bit_b ^ carry
            carry = (bit_a and bit_b) or (carry and (bit_a ^ bit_b))

            result = ("1" if new_bit else "0") + result
            i_a -= 1
            i_b -= 1

        return result
