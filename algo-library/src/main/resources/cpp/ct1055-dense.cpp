class Solution {
public:
    vector<string> rankScores(vector<int>& scores) { // @5
        int n = int(scores.size()); // @6
        vector<string> out; // @7
        sort(scores.begin(), scores.end()); // @8
        int rank = 0; // @9
        for (int step = 0; step < n; ++step) { // @10
            int i = n - 1 - step; // @11
            if (step == 0 || scores[i] != scores[i + 1]) { // @12
                rank += 1; // @13
            }
            long long value = abs(1LL * scores[i]); // @15
            string sign = scores[i] < 0 ? "-" : ""; // @16
            string frac = to_string(100 + value % 100).substr(1); // @17
            string row = sign + to_string(value / 100) + "." + frac + " " + to_string(rank); // @18
            out.push_back(row); // @19
        }
        return out; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=0 && a.size()<=40,"数组长度无效。");
return s.rankScores(a);
