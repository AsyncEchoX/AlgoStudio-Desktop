class Solution {
public:
    string simplifyPath(const string& path) { // @5
        vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= path.size(); ++end) if (end == path.size() || path[end] == "/"s[0]) { parts.push_back(path.substr(start, end - start)); start = end + 1; } return parts; }(); // @6
        vector<string> stack = vector<string>(); // @7
        for (const auto& part : parts) { // @8
            bool ignored = part == ""s || part == "."s; // @9
            if (ignored) { // @10
                continue; // @11
            }
            if (part == ".."s) { // @13
                if (int(stack.size()) > 0) { // @14
                    stack.pop_back(); // @15
                }
            } else { // @17
                stack.push_back(part); // @18
            }
        }
        return "/"s + [&] { string text; for (int k = 0; k < int(stack.size()); ++k) { if (k) text += "/"s; text += stack[k]; } return text; }(); // @21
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
