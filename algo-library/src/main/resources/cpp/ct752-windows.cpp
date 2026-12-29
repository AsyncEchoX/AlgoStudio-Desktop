class Solution {
public:
    vector<int> consecutiveNumbers(vector<int>& logs) { // @5
        int n = int(logs.size()); // @6
        vector<int> hits; // @7
        for (int i = 2; i < n; ++i) { // @8
            if (logs[i] == logs[i - 1] && logs[i] == logs[i - 2]) { // @9
                hits.push_back(logs[i]); // @10
            }
        }
        sort(hits.begin(),hits.end()); // @13
        vector<int> out; // @14
        for (int x : hits) { // @15
            if (out.empty() || out.back() != x) { // @16
                out.push_back(x); // @17
            }
        }
        return out; // @20
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=0 && a.size()<=40,"数组长度无效。");
return s.consecutiveNumbers(a);
