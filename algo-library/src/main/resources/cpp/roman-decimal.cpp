class Solution {
public:
    string intToRoman(int num) { // @5
        vector<string> ones = vector<string>{""s, "I"s, "II"s, "III"s, "IV"s, "V"s, "VI"s, "VII"s, "VIII"s, "IX"s}; // @6
        vector<string> tens = vector<string>{""s, "X"s, "XX"s, "XXX"s, "XL"s, "L"s, "LX"s, "LXX"s, "LXXX"s, "XC"s}; // @7
        vector<string> hundreds = vector<string>{""s, "C"s, "CC"s, "CCC"s, "CD"s, "D"s, "DC"s, "DCC"s, "DCCC"s, "CM"s}; // @8
        vector<string> thousands = vector<string>{""s, "M"s, "MM"s, "MMM"s}; // @9
        int a = num / 1000; // @10
        int b = num / 100 % 10; // @11
        int c = num / 10 % 10; // @12
        int d = num % 10; // @13
        return thousands[a] + hundreds[b] + tens[c] + ones[d]; // @14
    }
};
%%
auto num = in.num();
in.check(1 <= num && num <= 3999, "num 取值为 1 至 3999。"s);
return s.intToRoman(num);
