class Solution {
public:
    long long chineseToNumber(const u16string& text) { // @5
        u16string digits = u"零一二三四五六七八九两"s; // @6
        u16string units = u"十百千万亿"s; // @7
        vector<int> weights = vector<int>{10, 100, 1000, 10000, 100000000}; // @8
        int start = text[0] == u'负' ? 1 : 0; // @9
        long long total = 0LL; // @10
        int section = 0; // @11
        int digit = 0; // @12
        for (int i = start; i < int(text.size()); ++i) { // @13
            char16_t ch = text[i]; // @14
            int number = int(digits.find(ch)); // @15
            if (number >= 0) { // @16
                digit = number == 10 ? 2 : number; // @17
                continue; // @18
            }
            int weight = weights[int(units.find(ch))]; // @20
            if (weight < 10000) { // @21
                if (digit == 0 && weight == 10) { // @22
                    digit = 1; // @23
                }
                section += digit * weight; // @25
            } else { // @26
                total += static_cast<long long>(section + digit) * weight; // @27
                section = 0; // @28
            }
            digit = 0; // @30
        }
        long long result = total + section + digit; // @32
        return start == 1 ? -result : result; // @33
    }
};
%%
auto text = in.text();
in.check(1 <= int(text.size()) && int(text.size()) <= 36, "text 长度应在 1 到 36 之间。"s);
u16string charsIn = u"零一二三四五六七八九两十百千万亿"s;
vector<int> unitsIn = vector<int>(16);
unitsIn[11] = 10;
unitsIn[12] = 100;
unitsIn[13] = 1000;
unitsIn[14] = 10000;
unitsIn[15] = 100000000;
int beginIn = text[0] == u'负' ? 1 : 0;
in.check(beginIn < int(text.size()), "负号后需要数字。"s);
int limitIn = 10000;
int bigIn = 1000000000;
bool digitIn = false;
bool usedIn = false;
bool gapIn = false;
for (int pIn = beginIn; pIn < int(text.size()); ++pIn) {
    int kIn = int(charsIn.find(text[pIn]));
    in.check(kIn >= 0, "请使用零至九、两、十、百、千、万、亿。"s);
    if (kIn == 0) {
        in.check(int(text.size()) == beginIn + 1 || pIn > beginIn && pIn + 1 < int(text.size()) && !gapIn && !digitIn, "零应单独表示零或连接两个有效数位。"s);
        gapIn = true;
        continue;
    }
    if (kIn <= 10) {
        in.check(!digitIn, "相邻数字之间应有位权单位。"s);
        digitIn = true;
        usedIn = true;
    } else {
        if (kIn <= 13) {
            in.check(unitsIn[kIn] < limitIn && (digitIn || kIn == 11 && !usedIn), "节内单位需要降序，十可省略开头的一。"s);
            limitIn = unitsIn[kIn];
            usedIn = true;
        } else {
            in.check(unitsIn[kIn] < bigIn && usedIn && !gapIn, "节单位需要按亿、万的次序出现，并有非空前缀。"s);
            bigIn = unitsIn[kIn];
            limitIn = 10000;
            usedIn = false;
        }
        digitIn = false;
    }
    gapIn = false;
}
return s.chineseToNumber(text);
