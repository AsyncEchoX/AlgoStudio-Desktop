class Solution {
public:
    string fractionToDecimal(int numerator, int denominator) { // @5
        long long a = std::abs(static_cast<long long>(numerator)); // @6
        long long b = std::abs(static_cast<long long>(denominator)); // @7
        string sign = a != 0 && (numerator < 0) != (denominator < 0) ? "-"s : ""s; // @8
        string prefix = sign + to_string(a / b); // @9
        long long rem = a % b; // @10
        if (rem == 0) { // @11
            return prefix; // @12
        }
        prefix += "."s; // @14
        string digits = string(); // @15
        long long slow = rem * 10 % b; // @16
        long long fast = slow * 10 % b; // @17
        while (slow != fast) { // @18
            slow = slow * 10 % b; // @19
            fast = fast * 100 % b; // @20
        }
        while (rem != slow) { // @22
            digits.push_back(char(static_cast<int>(rem * 10 / b) + 48)); // @23
            rem = rem * 10 % b; // @24
            slow = slow * 10 % b; // @25
        }
        if (rem != 0) { // @27
            digits.push_back('('); // @28
            while (true) { // @29
                digits.push_back(char(static_cast<int>(rem * 10 / b) + 48)); // @30
                rem = rem * 10 % b; // @31
                if (rem == slow) { // @32
                    break; // @33
                }
            }
            digits.push_back(')'); // @36
        }
        return prefix + digits; // @38
    }
};
%%
auto numerator = in.num();
auto denominator = in.num();
in.check(denominator != 0 && std::abs(static_cast<long long>(denominator)) <= 500, "分母不能为零，绝对值不超过 500。"s);
return s.fractionToDecimal(numerator, denominator);
