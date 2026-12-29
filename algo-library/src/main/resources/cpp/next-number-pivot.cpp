class Solution {
public:
    int nextGreaterElement(int n) { // @5
        string text = to_string(n); // @6
        vector<char> digits = vector<char>(text.begin(), text.end()); // @7
        int i = int(digits.size()) - 2; // @8
        while (i >= 0 && digits[i] >= digits[i + 1]) { // @9
            i -= 1; // @10
        }
        if (i < 0) { // @12
            return -1; // @13
        }
        int j = int(digits.size()) - 1; // @15
        while (digits[j] <= digits[i]) { // @16
            j -= 1; // @17
        }
        char tmp = digits[i]; // @19
        digits[i] = digits[j]; // @20
        digits[j] = tmp; // @21
        int left = i + 1; // @22
        int right = int(digits.size()) - 1; // @23
        while (left < right) { // @24
            tmp = digits[left]; // @25
            digits[left] = digits[right]; // @26
            digits[right] = tmp; // @27
            left += 1; // @28
            right -= 1; // @29
        }
        long long value = stoll(string(digits.begin(), digits.end())); // @31
        return value <= 2147483647 ? static_cast<int>(value) : -1; // @32
    }
};
%%
auto n = in.num();
in.check(n > 0, "请输入正整数。"s);
return s.nextGreaterElement(n);
