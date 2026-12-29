class Solution {
public:
    bool judgePoint24(vector<int>& cards) { // @5
        vector<vector<double>> pairs = vector<vector<double>>(); // @6
        for (int mask = 0; mask < 16; ++mask) { // @7
            pairs.push_back(vector<double>()); // @8
        }
        for (int i = 0; i < 4; ++i) { // @10
            for (int j = i + 1; j < 4; ++j) { // @11
                int mask = 1 << i | 1 << j; // @12
                pairs[mask] = combine(cards[i], cards[j]); // @13
            }
        }
        for (int mask = 1; mask < 15; ++mask) { // @16
            if (int(pairs[mask].size()) == 0) { // @17
                continue; // @18
            }
            int rest = 15 ^ mask; // @20
            for (double x : pairs[mask]) { // @21
                if (mask < rest) { // @22
                    for (double y : pairs[rest]) { // @23
                        bool ok = hit(x, y); // @24
                        if (ok) { // @25
                            return true; // @26
                        }
                    }
                }
                for (int i = 0; i < 4; ++i) { // @30
                    if ((rest & 1 << i) == 0) { // @31
                        continue; // @32
                    }
                    int last = __builtin_popcount((unsigned) ((rest ^ 1 << i) - 1)); // @34
                    vector<double> triple = combine(x, cards[i]); // @35
                    for (double value : triple) { // @36
                        bool ok = hit(value, cards[last]); // @37
                        if (ok) { // @38
                            return true; // @39
                        }
                    }
                }
            }
        }
        return false; // @45
    }

    vector<double> combine(double a, double b) { // @48
        vector<double> choices = vector<double>(); // @49
        choices.push_back(a + b); // @50
        choices.push_back(a * b); // @51
        choices.push_back(a - b); // @52
        choices.push_back(b - a); // @53
        if (std::abs(b) > 1e-09) { // @54
            choices.push_back(a / b); // @55
        }
        if (std::abs(a) > 1e-09) { // @57
            choices.push_back(b / a); // @58
        }
        return choices; // @60
    }

    bool hit(double a, double b) { // @63
        double eps = 1e-07; // @64
        if (std::abs(a + b - 24) < eps || std::abs(a * b - 24) < eps || std::abs(std::abs(a - b) - 24) < eps) { // @65
            return true; // @66
        }
        return std::abs(b) > 1e-09 && std::abs(a / b - 24) < eps || std::abs(a) > 1e-09 && std::abs(b / a - 24) < eps; // @68
    }
};
%%
auto cards = in.ints();
in.check(4 <= int(cards.size()) && int(cards.size()) <= 4, "cards 长度应在 4 到 4 之间。"s);
for (int item : cards) {
    in.check(1 <= item && item <= 9, "cards 每个值应在 1 至 9 之间。"s);
}
return s.judgePoint24(cards);
