class Solution {
public:
    string nearestPalindromic(string text) { // @5
        long long value = stoll(text); // @6
        long long low = 1; // @7
        long long high = value; // @8
        int selfCount = text == string(text.rbegin(),text.rend()) ? 1 : 0; // @9
        while (low < high) { // @10
            long long mid = (low + high) / 2; // @11
            long long count = -selfCount; // @12
            for (int side = 0; side < 2; ++side) { // @13
                long long bound = side == 0 ? value + mid : value - mid - 1; // @14
                string s = to_string(bound); // @15
                int n = int(s.size()); // @16
                int k = n / 2; // @17
                string left = s.substr(0,n-k); // @18
                string tail = s.substr(0,k); reverse(tail.begin(),tail.end()); // @19
                long long power = 1; // @20
                for (int i = 0; i < k; ++i) { // @21
                    power *= 10; // @22
                }
                long long total = stoll(left) + power - 1; // @24
                if (stoll(left+tail) <= bound) { // @25
                    total += 1; // @26
                }
                count += side == 0 ? total : -total; // @28
            }
            if (count > 0) { // @30
                high = mid; // @31
            }
            else { // @33
                low = mid + 1; // @34
            }
        }
        string smaller = to_string(value - low); // @37
        if (smaller == string(smaller.rbegin(),smaller.rend())) { // @38
            return smaller; // @39
        }
        return to_string(value+low); // @41
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[1-9][0-9]{0,17}")),"需要至多十八位的正整数。");
return s.nearestPalindromic(t);
