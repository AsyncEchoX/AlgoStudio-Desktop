class Solution {
public:
    string simplifyPath(const string& path) { // @5
        string out = string(); // @6
        int i = 0; // @7
        while (i < int(path.size())) { // @8
            if (path[i] == '/') { // @9
                i += 1; // @10
                continue; // @11
            }
            int start = i; // @13
            while (i < int(path.size()) && path[i] != '/') { // @14
                i += 1; // @15
            }
            string part = path.substr(start, i - start); // @17
            if (part == "."s) { // @18
                continue; // @19
            }
            if (part == ".."s) { // @21
                while (int(out.size()) > 0 && out[int(out.size()) - 1] != '/') { // @22
                    out.pop_back(); // @23
                }
                if (int(out.size()) > 0) { // @25
                    out.pop_back(); // @26
                }
            } else { // @28
                out.push_back('/'); // @29
                for (char ch : part) { // @30
                    out.push_back(ch); // @31
                }
            }
        }
        return int(out.size()) == 0 ? "/"s : out; // @35
    }
};
%%
auto path = in.line();
in.check(1 <= int(path.size()) && int(path.size()) <= 96, "path 长度应在 1 到 96 之间。"s);
for (char symbol : path) {
    in.check("/abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._- "s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(path[0] == '/', "请输入以斜杠开头的绝对路径。"s);
return s.simplifyPath(path);
