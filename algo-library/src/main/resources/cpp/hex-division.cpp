class Solution {
public:
    string toHex(int num) { // @5
        if (num == 0) { // @6
            return "0"s; // @7
        }
        long long value = static_cast<long long>(num); // @9
        if (value < 0) { // @10
            value += 4294967296LL; // @11
        }
        string digits = "0123456789abcdef"s; // @13
        string out = string(); // @14
        while (value > 0) { // @15
            int idx = static_cast<int>(value % 16); // @16
            out.push_back(digits[idx]); // @17
            value = value / 16; // @18
        }
        return string(out.rbegin(), out.rend()); // @20
    }
};
%%
auto num = in.num();
in.check(-2147483648LL <= num && num <= 2147483647, "num 取值为 -2147483648 至 2147483647。"s);
return s.toHex(num);
