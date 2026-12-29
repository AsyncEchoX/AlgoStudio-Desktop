class Solution {
public:
    int maxUncrossedLines(const vector<int>& a, const vector<int>& b) { // @5
        int n = int(b.size()); // @6
        unordered_map<int, vector<int>> pos; // @7
        for (int j = 0; j < n; j++) { // @8
            pos[b[j]].push_back(j); // @9
        }
        vector<int> tails(n); // @11
        int size = 0; // @12
        for (int x : a) { // @13
            if (!pos.count(x)) { // @14
                continue; // @15
            }
            const auto& list = pos.at(x); // @17
            for (int k = int(list.size()) - 1; k >= 0; k--) { // @18
                int j = list[k]; // @19
                int lo = 0; // @20
                int hi = size; // @21
                while (lo < hi) { // @22
                    int mid = (lo + hi) / 2; // @23
                    if (tails[mid] < j) { // @24
                        lo = mid + 1; // @25
                    } else { // @26
                        hi = mid; // @27
                    }
                }
                tails[lo] = j; // @30
                if (lo == size) { // @31
                    size++; // @32
                }
            }
        }
        return size; // @36
    }
};
%%
auto a = in.ints();
auto b = in.ints();
for (const auto& v : {a, b}) {
    in.check(!v.empty() && v.size() <= 24, "每行须有 1 至 24 个数。");
    for (int x : v) in.check(x >= 1 && x <= 2000, "数字应介于 1 和 2000。");
}
return s.maxUncrossedLines(a, b);
