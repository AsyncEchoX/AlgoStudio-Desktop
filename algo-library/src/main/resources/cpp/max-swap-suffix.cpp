class Solution {
public:
    int maximumSwap(int num) { // @5
        string text = to_string(num); // @6
        vector<char> digits = vector<char>(text.begin(), text.end()); // @7
        int right = int(digits.size()) - 1; // @8
        int a = -1; // @9
        int b = -1; // @10
        for (int i = int(digits.size()) - 2; i > -1; --i) { // @11
            if (digits[i] > digits[right]) { // @12
                right = i; // @13
            } else { // @14
                if (digits[i] < digits[right]) { // @15
                    a = i; // @16
                    b = right; // @17
                }
            }
        }
        if (a >= 0) { // @21
            char tmp = digits[a]; // @22
            digits[a] = digits[b]; // @23
            digits[b] = tmp; // @24
        }
        return stoi(string(digits.begin(), digits.end())); // @26
    }
};
%%
auto num = in.num();
in.check(0 <= num && num <= 100000000, "num 取值为 0 至 100000000。"s);
return s.maximumSwap(num);
