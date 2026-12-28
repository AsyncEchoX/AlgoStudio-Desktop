class Solution {
public:
    bool isValid(string s) { // @5
        string buf = s; // @6
        int i = 0; // @7
        while (i + 1 < int(buf.size())) { // @8
            char x = buf[i], y = buf[i+1]; // @9
            bool pair = (x == '(' && y == ')') || (x == '[' && y == ']') || (x == '{' && y == '}'); // @10
            if (pair) { // @11
                buf.erase(i, 2); // @12
                i = max(0, i - 1); // @13
            } else { // @14
                i++; // @15
            }
        }
        return buf.empty(); // @18
    }
};
%%
auto a = in.line();
in.check(a.size() <= 128 && a.find_first_not_of("()[]{}") == string::npos, "只允许六种括号，最多 128 个字符");
return s.isValid(a);
