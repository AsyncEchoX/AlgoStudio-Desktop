class Solution {
public:
    long long smallestDifference(vector<int>& a, vector<int>& b) { // @5
        if (int(a.size()) > int(b.size())) { // @6
            long long answer = closest(b, a); // @7
            return answer; // @8
        }
        long long answer = closest(a, b); // @10
        return answer; // @11
    }

    long long closest(vector<int>& keys, vector<int>& values) { // @14
        sort(keys.begin(), keys.end()); // @15
        long long best = 4294967296LL; // @16
        for (int value : values) { // @17
            int left = 0; // @18
            int right = int(keys.size()); // @19
            while (left < right) { // @20
                int mid = (left + right) / 2; // @21
                if (keys[mid] < value) { // @22
                    left = mid + 1; // @23
                } else { // @24
                    right = mid; // @25
                }
            }
            if (left < int(keys.size())) { // @28
                best = std::min(best, static_cast<long long>(keys[left]) - value); // @29
            }
            if (left > 0) { // @31
                best = std::min(best, static_cast<long long>(value) - keys[left - 1]); // @32
            }
        }
        return best; // @35
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(1 <= int(a.size()) && int(a.size()) <= 48, "a 长度应在 1 到 48 之间。"s);
for (int item : a) {
    in.check(-2147483648LL <= item && item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 48, "b 长度应在 1 到 48 之间。"s);
for (int item : b) {
    in.check(-2147483648LL <= item && item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.smallestDifference(a, b);
