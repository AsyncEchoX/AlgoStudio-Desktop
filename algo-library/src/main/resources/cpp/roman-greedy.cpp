class Solution {
public:
    string intToRoman(int num) { // @5
        vector<int> values = vector<int>{1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1}; // @6
        vector<string> forms = vector<string>{"M"s, "CM"s, "D"s, "CD"s, "C"s, "XC"s, "L"s, "XL"s, "X"s, "IX"s, "V"s, "IV"s, "I"s}; // @7
        string ans = ""s; // @8
        for (int i = 0; i < int(values.size()); ++i) { // @9
            while (num >= values[i]) { // @10
                ans += forms[i]; // @11
                num -= values[i]; // @12
            }
            if (num == 0) { // @14
                break; // @15
            }
        }
        return ans; // @18
    }
};
%%
auto num = in.num();
in.check(1 <= num && num <= 3999, "num 取值为 1 至 3999。"s);
return s.intToRoman(num);
