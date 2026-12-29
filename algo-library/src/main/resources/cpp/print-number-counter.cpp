class Solution {
public:
    vector<int> printNumbers(int n) { // @5
        vector<char> digits = vector<char>(n); // @6
        fill(digits.begin(), digits.end(), '0'); // @7
        vector<int> sequenceOut = vector<int>(); // @8
        while (true) { // @9
            int pos = n - 1; // @10
            while (pos >= 0 && digits[pos] == '9') { // @11
                digits[pos] = '0'; // @12
                pos -= 1; // @13
            }
            if (pos < 0) { // @15
                break; // @16
            }
            digits[pos] = char(static_cast<int>(digits[pos]) + 1); // @18
            int value = stoi(string(digits.begin(), digits.end())); // @19
            sequenceOut.push_back(value); // @20
        }
        return sequenceOut; // @22
    }
};
%%
auto n = in.num();
in.check(1 <= n && n <= 3, "n 取值为 1 至 3。"s);
return s.printNumbers(n);
