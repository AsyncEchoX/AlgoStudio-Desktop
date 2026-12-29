class Solution {
public:
    vector<int> consecutiveNumbers(vector<int>& logs) { // @5
        int n = int(logs.size()); // @6
        set<int> hits; // @7
        int run = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            if (i > 0 && logs[i] == logs[i - 1]) { // @10
                run += 1; // @11
            }
            else { // @13
                run = 1; // @14
            }
            if (run == 3) { // @16
                hits.insert(logs[i]); // @17
            }
        }
        return vector<int>(hits.begin(),hits.end()); // @20
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=0 && a.size()<=40,"数组长度无效。");
return s.consecutiveNumbers(a);
