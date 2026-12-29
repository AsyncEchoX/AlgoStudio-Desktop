class Solution {
public:
    string nearestPalindromic(string text) { // @5
        long long value = stoll(text); // @6
        int n = int(text.size()); // @7
        int half = (n + 1) / 2; // @8
        long long prefix = stoll(text.substr(0,half)); // @9
        long long base = 1; // @10
        for (int i = 1; i < n; ++i) { // @11
            base *= 10; // @12
        }
        vector<long long> choices{base - 1,base * 10 + 1}; // @14
        for (long long p = prefix - 1; p <= prefix + 1; ++p) { // @15
            string left = to_string(p); // @16
            if (int(left.size()) == half && p > 0) { // @17
                string tail = left.substr(0,n/2); reverse(tail.begin(),tail.end()); // @18
                choices.push_back(stoll(left + tail)); // @19
            }
        }
        long long best = base - 1; // @22
        for (long long x : choices) { // @23
            if (x != value) { // @24
                long long gap = abs(x - value); // @25
                if (gap < abs(best - value) || (gap == abs(best - value) && x < best)) { // @26
                    best = x; // @27
                }
            }
        }
        return to_string(best); // @31
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[1-9][0-9]{0,17}")),"需要至多十八位的正整数。");
return s.nearestPalindromic(t);
