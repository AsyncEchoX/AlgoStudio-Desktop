class Solution {
public:
    int nextGreaterElement(int n) { // @5
        string text = to_string(n); // @6
        vector<int> counts = vector<int>(10); // @7
        for (int i = int(text.size()) - 1; i > -1; --i) { // @8
            int current = (text[i] - '0'); // @9
            counts[current] += 1; // @10
            for (int x = current + 1; x < 10; ++x) { // @11
                if (counts[x] == 0) { // @12
                    continue; // @13
                }
                counts[x] -= 1; // @15
                string prefix = text.substr(0, i - 0) + to_string(x); // @16
                long long value = stoll(prefix); // @17
                for (int y = 0; y < 10; ++y) { // @18
                    for (int j = 0; j < counts[y]; ++j) { // @19
                        value = value * 10 + y; // @20
                    }
                }
                if (value > 2147483647) { // @23
                    return -1; // @24
                }
                return static_cast<int>(value); // @26
            }
        }
        return -1; // @29
    }
};
%%
auto n = in.num();
in.check(n > 0, "请输入正整数。"s);
return s.nextGreaterElement(n);
