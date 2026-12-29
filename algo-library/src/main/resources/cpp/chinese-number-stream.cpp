class Solution {
public:
    string toChinese(long long num) { // @5
        if (num == 0) { // @6
            return "零"s; // @7
        }
        string text = to_string(std::abs(num)); // @9
        vector<string> symbols = vector<string>{"零"s, "一"s, "二"s, "三"s, "四"s, "五"s, "六"s, "七"s, "八"s, "九"s}; // @10
        vector<string> small = vector<string>{""s, "十"s, "百"s, "千"s}; // @11
        vector<string> large = vector<string>{""s, "万"s, "亿"s}; // @12
        string ans = ""s; // @13
        bool active = false; // @14
        bool zero = false; // @15
        for (int i = 0; i < int(text.size()); ++i) { // @16
            int pos = int(text.size()) - i - 1; // @17
            int digitValue = (text[i] - '0'); // @18
            if (digitValue == 0) { // @19
                zero = true; // @20
            } else { // @21
                if (zero) { // @22
                    ans += "零"s; // @23
                }
                if (!(i == 0 && digitValue == 1 && pos % 4 == 1)) { // @25
                    ans += symbols[digitValue]; // @26
                }
                ans += small[pos % 4]; // @28
                active = true; // @29
                zero = false; // @30
            }
            if (pos % 4 == 0 && active) { // @32
                ans += large[pos / 4]; // @33
                active = false; // @34
                zero = false; // @35
            }
        }
        return num < 0 ? "负"s + ans : ans; // @38
    }
};
%%
istringstream numberInput(in.line());
long long num;
in.check(bool(numberInput >> num) && (numberInput >> ws).eof(), "需要 64 位整数");
in.check(-999999999999LL <= num && num <= 999999999999LL, "num 取值为 -999999999999 至 999999999999。"s);
return s.toChinese(num);
