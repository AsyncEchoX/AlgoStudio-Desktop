class Solution {
public:
    string numberToWords(int num) { // @5
        if (num == 0) { // @6
            return "Zero"s; // @7
        }
        vector<string> words = vector<string>(); // @9
        spell(num, words); // @10
        return [&] { string text; for (int k = 0; k < int(words.size()); ++k) { if (k) text += " "s; text += words[k]; } return text; }(); // @11
    }

    void spell(int num, vector<string>& words) { // @14
        if (num == 0) { // @15
            return; // @16
        }
        if (num < 20) { // @18
            vector<string> small = vector<string>{""s, "One"s, "Two"s, "Three"s, "Four"s, "Five"s, "Six"s, "Seven"s, "Eight"s, "Nine"s, "Ten"s, "Eleven"s, "Twelve"s, "Thirteen"s, "Fourteen"s, "Fifteen"s, "Sixteen"s, "Seventeen"s, "Eighteen"s, "Nineteen"s}; // @19
            words.push_back(small[num]); // @20
            return; // @21
        }
        if (num < 100) { // @23
            vector<string> tens = vector<string>{""s, ""s, "Twenty"s, "Thirty"s, "Forty"s, "Fifty"s, "Sixty"s, "Seventy"s, "Eighty"s, "Ninety"s}; // @24
            words.push_back(tens[num / 10]); // @25
            spell(num % 10, words); // @26
            return; // @27
        }
        vector<int> powers = vector<int>{1000000000, 1000000, 1000, 100}; // @29
        vector<string> names = vector<string>{"Billion"s, "Million"s, "Thousand"s, "Hundred"s}; // @30
        for (int i = 0; i < 4; ++i) { // @31
            int unit = powers[i]; // @32
            if (num >= unit) { // @33
                spell(num / unit, words); // @34
                words.push_back(names[i]); // @35
                spell(num % unit, words); // @36
                return; // @37
            }
        }
        return; // @40
    }
};
%%
auto num = in.num();
in.check(0 <= num && num <= 2147483647, "num 取值为 0 至 2147483647。"s);
return s.numberToWords(num);
