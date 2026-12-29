class Solution {
public:
    long long chineseToNumber(const u16string& text) { // @5
        int start = text[0] == u'负' ? 1 : 0; // @6
        long long number = evaluate(text, start, int(text.size())); // @7
        return start == 1 ? -number : number; // @8
    }

    long long evaluate(const u16string& text, int left, int right) { // @11
        while (left < right && text[left] == u'零') { // @12
            left += 1; // @13
        }
        if (left == right) { // @15
            return 0LL; // @16
        }
        u16string units = u"十百千万亿"s; // @18
        vector<int> powers = vector<int>{10, 100, 1000, 10000, 100000000}; // @19
        int best = -1; // @20
        int split = left; // @21
        for (int i = left; i < right; ++i) { // @22
            int level = int(units.find(text[i])); // @23
            if (level > best) { // @24
                best = level; // @25
                split = i; // @26
            }
        }
        if (best < 0) { // @29
            u16string digits = u"零一二三四五六七八九两"s; // @30
            int d = int(digits.find(text[left])); // @31
            return d == 10 ? 2LL : d; // @32
        }
        long long factor = evaluate(text, left, split); // @34
        long long rest = evaluate(text, split + 1, right); // @35
        if (split == left) { // @36
            factor = 1LL; // @37
        }
        return factor * powers[best] + rest; // @39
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
