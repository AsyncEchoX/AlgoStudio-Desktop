class Solution {
public:
    vector<int> activeBusinesses(vector<int>& ids, vector<string>& events, vector<int>& values) { // @5
        int n = int(ids.size()); // @6
        unordered_map<string, long long> sums; // @7
        unordered_map<string, int> counts; // @8
        for (int i = 0; i < n; ++i) { // @9
            string t = events[i]; // @10
            sums[t] += values[i]; // @11
            counts[t] += 1; // @12
        }
        unordered_map<int, int> score; // @14
        for (int i = 0; i < n; ++i) { // @15
            int id = ids[i]; // @16
            string t = events[i]; // @17
            long long scaled = (long long) values[i] * counts.at(t); // @18
            if (scaled > sums.at(t)) { // @19
                score[id] += 1; // @20
            }
        }
        vector<int> out; // @23
        for (auto [id, cnt] : score) { // @24
            if (cnt >= 2) { // @25
                out.push_back(id); // @26
            }
        }
        sort(out.begin(), out.end()); // @29
        return out; // @30
    }
};
%%
auto b=in.ints();auto e=in.words();auto c=in.ints();
in.check(int(b.size()) <= 32 && int(e.size()) == int(b.size()) && int(c.size()) == int(b.size()),"三列记录数应相同且至多三十二行。");
set<pair<int,string>> seen;
for(int i=0;i<int(b.size());i++)in.check(b[i]>=0 && c[i]>=0 && regex_match(e[i],regex("[A-Za-z]{1,16}")) && seen.emplace(b[i],e[i]).second,"业务或事件记录无效。");


return s.activeBusinesses(b,e,c);
