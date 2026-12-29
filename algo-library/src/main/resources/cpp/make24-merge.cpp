class Solution {
public:
    bool judgePoint24(vector<int>& cards) { // @5
        vector<double> nums = vector<double>(4); // @6
        for (int i = 0; i < 4; ++i) { // @7
            nums[i] = cards[i] * 1.0; // @8
        }
        bool possible = search(nums); // @10
        return possible; // @11
    }

    bool search(vector<double>& nums) { // @14
        int n = int(nums.size()); // @15
        if (n == 2) { // @16
            bool match = hit(nums[0], nums[1]); // @17
            return match; // @18
        }
        for (int i = 0; i < n; ++i) { // @20
            for (int j = i + 1; j < n; ++j) { // @21
                vector<double> reduced = vector<double>(n - 1); // @22
                int pos = 0; // @23
                for (int k = 0; k < n; ++k) { // @24
                    if (k != i && k != j) { // @25
                        reduced[pos] = nums[k]; // @26
                        pos += 1; // @27
                    }
                }
                vector<double> choices = combine(nums[i], nums[j]); // @30
                for (double value : choices) { // @31
                    reduced[pos] = value; // @32
                    bool ok = search(reduced); // @33
                    if (ok) { // @34
                        return true; // @35
                    }
                }
            }
        }
        return false; // @40
    }

    vector<double> combine(double a, double b) { // @43
        vector<double> choices = vector<double>(); // @44
        choices.push_back(a + b); // @45
        choices.push_back(a * b); // @46
        choices.push_back(a - b); // @47
        choices.push_back(b - a); // @48
        if (std::abs(b) > 1e-09) { // @49
            choices.push_back(a / b); // @50
        }
        if (std::abs(a) > 1e-09) { // @52
            choices.push_back(b / a); // @53
        }
        return choices; // @55
    }

    bool hit(double a, double b) { // @58
        double eps = 1e-07; // @59
        if (std::abs(a + b - 24) < eps || std::abs(a * b - 24) < eps || std::abs(std::abs(a - b) - 24) < eps) { // @60
            return true; // @61
        }
        return std::abs(b) > 1e-09 && std::abs(a / b - 24) < eps || std::abs(a) > 1e-09 && std::abs(b / a - 24) < eps; // @63
    }
};
%%
auto cards = in.ints();
in.check(4 <= int(cards.size()) && int(cards.size()) <= 4, "cards 长度应在 4 到 4 之间。"s);
for (int item : cards) {
    in.check(1 <= item && item <= 9, "cards 每个值应在 1 至 9 之间。"s);
}
return s.judgePoint24(cards);
