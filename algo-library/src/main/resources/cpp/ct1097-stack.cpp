class Solution {
public:
    bool isValid(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<char> stack(n); // @7
        int top = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            char ch = s[i]; // @10
            if (ch == 'c') { // @11
                if (top < 2 || stack[top - 2] != 'a' || stack[top - 1] != 'b') { // @12
                    return false; // @13
                }
                top -= 2; // @15
            } else { // @16
                stack[top] = ch; // @17
                ++top; // @18
            }
        }
        return top == 0; // @21
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,120);
for(char ch:a) in.check(string("abc").find(ch)!=string::npos,"请检查字符串字符。");
return s.isValid(a);
