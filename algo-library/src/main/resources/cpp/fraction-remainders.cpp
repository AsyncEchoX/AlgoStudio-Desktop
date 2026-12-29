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
        unordered_map<long long, int> positions = unordered_map<long long, int>(); // @16
        while (rem != 0 && !positions.contains(rem)) { // @17
            positions[rem] = int(digits.size()); // @18
            rem *= 10; // @19
            digits.push_back(char(static_cast<int>(rem / b) + 48)); // @20
            rem %= b; // @21
        }
        string text = digits; // @23
        if (rem == 0) { // @24
            return prefix + text; // @25
        }
        int pivot = positions[rem]; // @27
        return prefix + text.substr(0, pivot - 0) + "("s + text.substr(pivot, (int(text.size())) - pivot) + ")"s; // @28
    }
};
%%
auto numerator = in.num();
auto denominator = in.num();
in.check(denominator != 0 && std::abs(static_cast<long long>(denominator)) <= 500, "分母不能为零，绝对值不超过 500。"s);
return s.fractionToDecimal(numerator, denominator);
