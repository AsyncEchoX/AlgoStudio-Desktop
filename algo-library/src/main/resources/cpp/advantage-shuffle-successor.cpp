class Solution {
public:
    vector<int> advantageCount(vector<int>& a, vector<int>& b) { // @5
        vector<int> pool = vector<int>(); // @6
        for (int x : a) { // @7
            pool.push_back(x); // @8
        }
        sort(pool.begin(), pool.end()); // @10
        vector<int> result = vector<int>(int(a.size())); // @11
        for (int i = 0; i < int(b.size()); ++i) { // @12
            int low = 0; // @13
            int high = int(pool.size()); // @14
            while (low < high) { // @15
                int mid = (low + high) / 2; // @16
                if (pool[mid] <= b[i]) { // @17
                    low = mid + 1; // @18
                } else { // @19
                    high = mid; // @20
                }
            }
            int pos = low == int(pool.size()) ? 0 : low; // @23
            result[i] = pool[pos]; // @24
            pool.erase(pool.begin() + pos); // @25
        }
        return result; // @27
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(1 <= int(a.size()) && int(a.size()) <= 28, "a 长度应在 1 到 28 之间。"s);
for (int item : a) {
    in.check(0 <= item && item <= 1000000000, "a 每个值应在 0 至 1000000000 之间。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 28, "b 长度应在 1 到 28 之间。"s);
for (int item : b) {
    in.check(0 <= item && item <= 1000000000, "b 每个值应在 0 至 1000000000 之间。"s);
}
in.check(int(a.size()) == int(b.size()), "两列长度应当相等。"s);
return s.advantageCount(a, b);
