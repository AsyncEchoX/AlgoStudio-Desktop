class Solution {
public:
    bool isValid(const string& s) { // @5
        vector<char> need; // @6 末端存放下一次期望读到的右括号
        for (int i = 0; i < int(s.size()); ++i) { // @7
            char c = s[i]; // @8
            if (c == '(' || c == '[' || c == '{') { // @9
                char closing = c == '(' ? ')' : c == '[' ? ']' : '}'; // @10
                need.push_back(closing); // @11
            } else { // @12
                if (need.empty() || need.back() != c) { // @13
                    return false; // @14
                }
                need.pop_back(); // @16
            }
        }
        return need.empty(); // @19
    }
};
%%
auto a = in.line();
in.check(a.size() <= 128 && a.find_first_not_of("()[]{}") == string::npos, "只允许六种括号，最多 128 个字符");
return s.isValid(a);
