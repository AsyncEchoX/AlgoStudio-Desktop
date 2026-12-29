class Solution {
public:
    vector<int> activeBusinesses(vector<int>& ids, vector<string>& events, vector<int>& values) { // @5
        int n = int(ids.size()); // @6
        unordered_map<int, int> score; // @7
        for (int i = 0; i < n; ++i) { // @8
            int id = ids[i]; // @9
            long long delta = 0; // @10
            for (int j = 0; j < n; ++j) { // @11
                if (events[i] == events[j]) { // @12
                    delta += (long long) values[i] - values[j]; // @13
                }
            }
            if (delta > 0) { // @16
                score[id] += 1; // @17
            }
        }
        vector<int> out; // @20
        for (auto [id, cnt] : score) { // @21
            if (cnt >= 2) { // @22
                out.push_back(id); // @23
            }
        }
        sort(out.begin(), out.end()); // @26
        return out; // @27
    }
};
%%
auto b=in.ints();auto e=in.words();auto c=in.ints();
in.check(int(b.size()) <= 32 && int(e.size()) == int(b.size()) && int(c.size()) == int(b.size()),"三列记录数应相同且至多三十二行。");
set<pair<int,string>> seen;
for(int i=0;i<int(b.size());i++)in.check(b[i]>=0 && c[i]>=0 && regex_match(e[i],regex("[A-Za-z]{1,16}")) && seen.emplace(b[i],e[i]).second,"业务或事件记录无效。");


return s.activeBusinesses(b,e,c);
