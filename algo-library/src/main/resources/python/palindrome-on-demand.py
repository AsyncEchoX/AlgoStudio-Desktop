class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def partition(self, text: str) -> list[list[str]]:  # @5
        ans = []  # @6
        path = []  # @7
        self.divide(text, 0, path, ans)  # @8
        return ans  # @9

    def divide(self, text: str, start: int, path: list[str], ans: list[list[str]]) -> None:  # @12
        if start == len(text):  # @13
            ans.append(path.copy())  # @14
            return  # @15
        for end in range(start, len(text)):  # @17
            left = start  # @18
            right = end  # @19
            while left < right and text[left] == text[right]:  # @20
                left += 1  # @21
                right -= 1  # @22
            if left >= right:  # @24
                path.append(text[start:end + 1])  # @25
                self.divide(text, end + 1, path, ans)  # @26
                path.pop()  # @27
        return  # @30
# %%
def solve(data, s):
    text = data.units()
    data.check(0 <= len(text) and len(text) <= 7, "text 长度应在 0 到 7 之间。")
    for unitIn in text:
        data.check(ord(unitIn) < 55296 or ord(unitIn) > 57343, "每个字符只能占一个 UTF-16 代码单元。")
    return s.partition(text)
