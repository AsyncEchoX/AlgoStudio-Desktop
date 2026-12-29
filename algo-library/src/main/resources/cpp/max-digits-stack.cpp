class Solution {
public:
    vector<int> maxNumber(vector<int>& a, vector<int>& b, int k) { // @5
        vector<int> best = vector<int>(k); // @6
        for (int count = std::max(0, k - int(b.size())); count < std::min(k, int(a.size())) + 1; ++count) { // @7
            vector<int> first = choose(a, count); // @8
            vector<int> second = choose(b, k - count); // @9
            vector<int> candidate = vector<int>(k); // @10
            int i = 0; // @11
            int j = 0; // @12
            for (int pos = 0; pos < k; ++pos) { // @13
                bool take = greater(first, i, second, j); // @14
                if (take) { // @15
                    candidate[pos] = first[i]; // @16
                    i += 1; // @17
                } else { // @18
                    candidate[pos] = second[j]; // @19
                    j += 1; // @20
                }
            }
            bool improve = greater(candidate, 0, best, 0); // @23
            if (improve) { // @24
                best = candidate; // @25
            }
        }
        return best; // @28
    }

    vector<int> choose(vector<int>& nums, int size) { // @31
        int drop = int(nums.size()) - size; // @32
        vector<int> stack = vector<int>(); // @33
        for (int digit : nums) { // @34
            while (drop > 0 && int(stack.size()) > 0 && stack.back() < digit) { // @35
                stack.pop_back(); // @36
                drop -= 1; // @37
            }
            stack.push_back(digit); // @39
        }
        vector<int> out = vector<int>(size); // @41
        for (int i = 0; i < size; ++i) { // @42
            out[i] = stack[i]; // @43
        }
        return out; // @45
    }

    bool greater(vector<int>& a, int i, vector<int>& b, int j) { // @48
        while (i < int(a.size()) && j < int(b.size()) && a[i] == b[j]) { // @49
            i += 1; // @50
            j += 1; // @51
        }
        return j == int(b.size()) || i < int(a.size()) && a[i] > b[j]; // @53
    }
};
%%
auto a = in.ints();
auto b = in.ints();
auto k = in.num();
in.check(0 <= int(a.size()) && int(a.size()) <= 12, "a 长度应在 0 到 12 之间。"s);
for (int item : a) {
    in.check(0 <= item && item <= 9, "a 每个值应在 0 至 9 之间。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 12, "b 长度应在 0 到 12 之间。"s);
for (int item : b) {
    in.check(0 <= item && item <= 9, "b 每个值应在 0 至 9 之间。"s);
}
in.check(int(a.size()) + int(b.size()) <= 16 && (0 <= k && k <= int(a.size()) + int(b.size())), "两列共至多 16 个数字，k 不能超出总长度。"s);
return s.maxNumber(a, b, k);
