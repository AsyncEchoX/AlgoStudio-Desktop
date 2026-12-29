class Solution {
public:
    vector<int> edit(const vector<int>& src, const vector<vector<string>>& ops) { // @5
        vector<int> a = src; // @6
        int n = int(src.size()); // @7
        int found = -1; a.resize(64); // @8
        for (int i = 0; i < int(ops.size()); ++i) { // @9
            const auto& op = ops[i]; // @10
            const string& c = op[0]; // @11
            int count = c == "insert" ? 3 : c == "reverse" ? 1 : 2; // @12
            if (int(op.size()) != count) throw invalid_argument("arguments"); // @13
            if (c == "remove") { // @14
                int p = stoi(op[1]); // @15
                if (p < 0 || p >= n) throw invalid_argument("index"); // @16
                for (int j = p; j + 1 < n; ++j) { // @17
                    a[j] = a[j + 1]; // @18
                }
                --n; // @20
            } else if (c == "find") { // @21
                int target = stoi(op[1]); // @22
                found = -1; // @23
                for (int j = 0; j < n; ++j) { // @24
                    if (a[j] == target) { // @25
                        found = j; // @26
                        break; // @27
                    }
                }
            } else if (c == "reverse") { // @30
                for (int l = 0, r = n - 1; l < r; ++l, --r) { // @31
                    int tmp = a[l]; // @32
                    a[l] = a[r]; // @33
                    a[r] = tmp; // @34
                }
            } else { // @36
                if (c != "head" && c != "tail" && c != "insert") throw invalid_argument(c); // @37
                int p = c == "head" ? 0 : c == "tail" ? n : stoi(op[1]); // @38
                int value = stoi(op.back()); // @39
                if (p < 0 || p > n || n == 64) throw invalid_argument("index"); // @40
                for (int j = n; j > p; --j) { // @41
                    a[j] = a[j - 1]; // @42
                }
                a[p] = value; // @44
                ++n; // @45
            }
        }
        return vector<int>(a.begin(),a.begin()+n); // @48
    }
};
%%
auto init = in.initial();
auto ops = in.operations();
for (const auto& op : ops) {
    for (size_t i = 1; i < op.size(); ++i) in.integer(op[i]);
}
return s.edit(init,ops);
