class Solution {
public:
    string thousandSeparator(int n) { // @5
        string digits = to_string(n); // @6
        string out = string(); // @7
        for (int i = 0; i < int(digits.size()); ++i) { // @8
            if (i > 0 && (int(digits.size()) - i) % 3 == 0) { // @9
                out.push_back('.'); // @10
            }
            out.push_back(digits[i]); // @12
        }
        return out; // @14
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 2147483647, "n 取值为 0 至 2147483647。"s);
return s.thousandSeparator(n);
