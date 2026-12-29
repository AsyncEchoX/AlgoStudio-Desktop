class Solution:  # @4 封装本题解法。
    def replaceWords(self,roots,sentence):  # @5
        words=sentence.split()  # @6
        roots.sort(key=len)  # @7
        for i in range(len(words)):  # @8
            word=words[i]  # @9
            for root in roots:  # @10
                if word.startswith(root):  # @11
                    words[i]=root  # @12
                    break  # @13
        return " ".join(words)  # @17
# %%
def solve(data,s):
    roots=data.words()
    sentence=data.line()
    data.check(len(roots)<=24 and len(sentence)<=80 and all(w.isascii() and w.isalpha() and w.islower() for w in sentence.split(" ")),"检查词数、句长和单词间空格。")
    for r in roots:
        data.check(1<=len(r)<=20 and r.isascii() and r.isalpha() and r.islower(),"词根由一至二十个小写字母组成。")
    return s.replaceWords(roots,sentence)
