class Solution {
public:
    string thousandSeparator(int n) { // @5
        if (n == 0) { // @6
            return "0"s; // @7
        }
        string out = string(); // @9
        int count = 0; // @10
        while (n > 0) { // @11
            out.push_back(char(48 + n % 10)); // @12
            n = n / 10; // @13
            count += 1; // @14
            if (count % 3 == 0 && n > 0) { // @15
                out.push_back('.'); // @16
            }
        }
        string text = out; // @19
        return string(text.rbegin(), text.rend()); // @20
    }
};
%%
auto n = in.num();
in.check(0 <= n && n <= 2147483647, "n 取值为 0 至 2147483647。"s);
return s.thousandSeparator(n);
