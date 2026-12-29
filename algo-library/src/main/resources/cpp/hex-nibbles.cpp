class Solution {
public:
    string toHex(int num) { // @5
        string digits = "0123456789abcdef"s; // @6
        string out = string(); // @7
        for (int shift = 28; shift > -1; shift += -4) { // @8
            int part = num >> shift & 15; // @9
            if (part != 0 || int(out.size()) > 0 || shift == 0) { // @10
                out.push_back(digits[part]); // @11
            }
        }
        return out; // @14
    }
};
%%
auto num = in.num();
in.check(-2147483648LL <= num && num <= 2147483647, "num 取值为 -2147483648 至 2147483647。"s);
return s.toHex(num);
