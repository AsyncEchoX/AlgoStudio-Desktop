class Solution {
public:
    string numberToWords(int num) { // @5
        if (num == 0) { // @6
            return "Zero"s; // @7
        }
        vector<string> small = vector<string>{""s, "One"s, "Two"s, "Three"s, "Four"s, "Five"s, "Six"s, "Seven"s, "Eight"s, "Nine"s, "Ten"s, "Eleven"s, "Twelve"s, "Thirteen"s, "Fourteen"s, "Fifteen"s, "Sixteen"s, "Seventeen"s, "Eighteen"s, "Nineteen"s}; // @9
        vector<string> tens = vector<string>{""s, ""s, "Twenty"s, "Thirty"s, "Forty"s, "Fifty"s, "Sixty"s, "Seventy"s, "Eighty"s, "Ninety"s}; // @10
        vector<string> scales = vector<string>{""s, "Thousand"s, "Million"s, "Billion"s}; // @11
        vector<string> words = vector<string>(); // @12
        int power = 1000000000; // @13
        for (int group = 3; group > -1; --group) { // @14
            int part = num / power % 1000; // @15
            power = power / 1000; // @16
            if (part == 0) { // @17
                continue; // @18
            }
            if (part >= 100) { // @20
                words.push_back(small[part / 100]); // @21
                words.push_back("Hundred"s); // @22
                part = part % 100; // @23
            }
            if (part >= 20) { // @25
                words.push_back(tens[part / 10]); // @26
                part = part % 10; // @27
            }
            if (part > 0) { // @29
                words.push_back(small[part]); // @30
            }
            if (group > 0) { // @32
                words.push_back(scales[group]); // @33
            }
        }
        return [&] { string text; for (int k = 0; k < int(words.size()); ++k) { if (k) text += " "s; text += words[k]; } return text; }(); // @36
    }
};
%%
auto num = in.num();
in.check(0 <= num && num <= 2147483647, "num 取值为 0 至 2147483647。"s);
return s.numberToWords(num);
