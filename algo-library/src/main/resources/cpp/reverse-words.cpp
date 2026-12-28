class Solution {
public:
    u16string reverseWords(const u16string& s) { // @5 使用 UTF-16 保存原句和结果，输入输出适配器负责编码转换
        int i = int(s.size()); // @6
        u16string out; // @7
        while (i > 0) { // @8
            while (i > 0 && s[i - 1] == ' ') { // @9
                i--; // @10
            }
            int end = i; // @12
            while (i > 0 && s[i - 1] != ' ') { // @13
                i--; // @14
            }
            if (i < end) { // @16
                if (!out.empty()) { // @17
                    out.push_back(' '); // @18
                }
                out.append(s, i, end - i); // @20 传入起点和长度，保持原单词内部顺序
            }
        }
        return out; // @23
    }
};
%%
auto x=in.text();
in.check(x.size()<=128,"句子最多 128 个编码单元");
return s.reverseWords(x);
