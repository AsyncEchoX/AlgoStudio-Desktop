class Solution {
public:
    int romanToInt(const string& text) { // @5
        vector<int> values = vector<int>{1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1}; // @6
        vector<string> forms = vector<string>{"M"s, "CM"s, "D"s, "CD"s, "C"s, "XC"s, "L"s, "XL"s, "X"s, "IX"s, "V"s, "IV"s, "I"s}; // @7
        unordered_map<string, int> table = unordered_map<string, int>(); // @8
        for (int i = 0; i < int(forms.size()); ++i) { // @9
            table[forms[i]] = values[i]; // @10
        }
        int total = 0; // @12
        int pos = 0; // @13
        while (pos < int(text.size())) { // @14
            if (pos + 1 < int(text.size()) && table.contains(text.substr(pos, (pos + 2) - pos))) { // @15
                total += table[text.substr(pos, (pos + 2) - pos)]; // @16
                pos += 2; // @17
            } else { // @18
                total += table[text.substr(pos, (pos + 1) - pos)]; // @19
                pos += 1; // @20
            }
        }
        return total; // @23
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 15, "text 长度应在 1 到 15 之间。"s);
for (char symbol : text) {
    in.check("IVXLCDM"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
vector<int> values = vector<int>{1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
vector<string> forms = vector<string>{"M"s, "CM"s, "D"s, "CD"s, "C"s, "XC"s, "L"s, "XL"s, "X"s, "IX"s, "V"s, "IV"s, "I"s};
string restIn = text;
int sumIn = 0;
for (int iIn = 0; iIn < int(values.size()); ++iIn) {
    while (restIn.starts_with(forms[iIn])) {
        sumIn += values[iIn];
        restIn = restIn.substr(int(forms[iIn].size()), (int(restIn.size())) - (int(forms[iIn].size())));
    }
}
in.check((1 <= sumIn && sumIn <= 3999) && int(restIn.size()) == 0, "罗马数字格式不正确。"s);
vector<string> ones = vector<string>{""s, "I"s, "II"s, "III"s, "IV"s, "V"s, "VI"s, "VII"s, "VIII"s, "IX"s};
vector<string> tens = vector<string>{""s, "X"s, "XX"s, "XXX"s, "XL"s, "L"s, "LX"s, "LXX"s, "LXXX"s, "XC"s};
vector<string> hundreds = vector<string>{""s, "C"s, "CC"s, "CCC"s, "CD"s, "D"s, "DC"s, "DCC"s, "DCCC"s, "CM"s};
vector<string> thousands = vector<string>{""s, "M"s, "MM"s, "MMM"s};
in.check(thousands[sumIn / 1000] + hundreds[sumIn / 100 % 10] + tens[sumIn / 10 % 10] + ones[sumIn % 10] == text, "应使用规范罗马数字。"s);
return s.romanToInt(text);
