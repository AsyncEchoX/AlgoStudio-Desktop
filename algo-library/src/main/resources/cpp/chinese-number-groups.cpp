class Solution {
public:
    string toChinese(long long num) { // @5
        if (num == 0) { // @6
            return "零"s; // @7
        }
        long long value = std::abs(num); // @9
        vector<string> units = vector<string>{""s, "万"s, "亿"s}; // @10
        long long scale = 100000000LL; // @11
        string ans = ""s; // @12
        bool gap = false; // @13
        for (int i = 2; i > -1; --i) { // @14
            int part = static_cast<int>(value / scale % 10000); // @15
            scale /= 10000; // @16
            if (part == 0) { // @17
                gap = true; // @18
                continue; // @19
            }
            if (ans != ""s && (gap || part < 1000)) { // @21
                ans += "零"s; // @22
            }
            string phrase = readGroup(part, ans == ""s); // @24
            ans += phrase + units[i]; // @25
            gap = false; // @26
        }
        return num < 0 ? "负"s + ans : ans; // @28
    }

    string readGroup(int part, bool leading) { // @31
        vector<string> symbols = vector<string>{"零"s, "一"s, "二"s, "三"s, "四"s, "五"s, "六"s, "七"s, "八"s, "九"s}; // @32
        vector<string> unit = vector<string>{""s, "十"s, "百"s, "千"s}; // @33
        string out = ""s; // @34
        int power = 1000; // @35
        bool pending = false; // @36
        for (int i = 3; i > -1; --i) { // @37
            int value = part / power % 10; // @38
            power /= 10; // @39
            if (value == 0) { // @40
                pending = out != ""s; // @41
                continue; // @42
            }
            if (pending) { // @44
                out += "零"s; // @45
            }
            if (!(leading && out == ""s && i == 1 && value == 1)) { // @47
                out += symbols[value]; // @48
            }
            out += unit[i]; // @50
            pending = false; // @51
        }
        return out; // @53
    }
};
%%
istringstream numberInput(in.line());
long long num;
in.check(bool(numberInput >> num) && (numberInput >> ws).eof(), "需要 64 位整数");
in.check(-999999999999LL <= num && num <= 999999999999LL, "num 取值为 -999999999999 至 999999999999。"s);
return s.toChinese(num);
