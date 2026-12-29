class Solution {
public:
    int maximumSwap(int num) { // @5
        string text = to_string(num); // @6
        vector<char> digits = vector<char>(text.begin(), text.end()); // @7
        vector<int> last = vector<int>(10); // @8
        fill(last.begin(), last.end(), -1); // @9
        for (int i = 0; i < int(digits.size()); ++i) { // @10
            last[(digits[i] - '0')] = i; // @11
        }
        for (int i = 0; i < int(digits.size()); ++i) { // @13
            int current = (digits[i] - '0'); // @14
            for (int value = 9; value > current; --value) { // @15
                if (last[value] > i) { // @16
                    int j = last[value]; // @17
                    char tmp = digits[i]; // @18
                    digits[i] = digits[j]; // @19
                    digits[j] = tmp; // @20
                    return stoi(string(digits.begin(), digits.end())); // @21
                }
            }
        }
        return num; // @25
    }
};
%%
auto num = in.num();
in.check(0 <= num && num <= 100000000, "num 取值为 0 至 100000000。"s);
return s.maximumSwap(num);
