class Solution {
public:
    vector<string> rankScores(vector<int>& scores) { // @5
        int n = int(scores.size()); // @6
        vector<string> out; // @7
        vector<int> ranks(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            unordered_set<int> higher; // @10
            for (int x : scores) { // @11
                if (x > scores[i]) { // @12
                    higher.insert(x); // @13
                }
            }
            ranks[i] = int(higher.size()) + 1; // @16
        }
        vector<int> order(n); // @18
        for (int i = 0; i < n; ++i) { // @19
            order[i] = i; // @20
        }
        stable_sort(order.begin(), order.end(), [&](int i, int j) { return ranks[i] < ranks[j]; }); // @22
        for (int i : order) { // @23
            int rank = ranks[i]; // @24
            long long value = abs(1LL * scores[i]); // @25
            string sign = scores[i] < 0 ? "-" : ""; // @26
            string frac = to_string(100 + value % 100).substr(1); // @27
            string row = sign + to_string(value / 100) + "." + frac + " " + to_string(rank); // @28
            out.push_back(row); // @29
        }
        return out; // @31
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=0 && a.size()<=40,"数组长度无效。");
return s.rankScores(a);
