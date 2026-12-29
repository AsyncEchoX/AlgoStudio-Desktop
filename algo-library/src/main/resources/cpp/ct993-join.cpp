class Solution {
public:
    vector<string> teamScores(vector<int>& ids, vector<string>& names, vector<vector<int>>& matches) { // @5
        int n = int(ids.size()); // @6
        vector<int> score(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            for (auto& p : matches) { // @9
                if (p[0] == ids[i] || p[1] == ids[i]) { // @10
                    int own = p[0] == ids[i] ? p[2] : p[3]; // @11
                    int other = p[0] == ids[i] ? p[3] : p[2]; // @12
                    if (own == other) { // @13
                        score[i] += 1; // @14
                    }
                    if (own > other) { // @16
                        score[i] += 3; // @17
                    }
                }
            }
        }
        vector<int> order(n); // @22
        for (int i = 0; i < n; ++i) { // @23
            order[i] = i; // @24
        }
        sort(order.begin(), order.end(), [&](int i, int j) { return score[i] != score[j] ? score[i] > score[j] : ids[i] < ids[j]; }); // @26
        vector<string> out; // @27
        for (int i : order) { // @28
            string row = to_string(ids[i]) + " " + names[i] + " " + to_string(score[i]); // @29
            out.push_back(row); // @30
        }
        return out; // @32
    }
};
%%
auto ids=in.ints();auto names=in.words();auto a=in.grid();
in.check(int(ids.size()) >= 1 && int(ids.size()) <= 16 && int(ids.size()) == int(names.size()) && int(a.size()) <= 32 && (int(a.size()) == 0 || int(a[0].size()) == 4),"球队或比赛数量无效。");
set<int> teams(ids.begin(),ids.end());in.check(teams.size()==ids.size(),"队号重复。");
for(auto& t:names)in.check(regex_match(t,regex("[a-zA-Z]{1,16}")),"队名无效。");
for(auto& p:a)in.check(teams.count(p[0])&&teams.count(p[1])&&p[0]!=p[1]&&p[2]>=0&&p[3]>=0,"比赛信息无效。");
return s.teamScores(ids,names,a);
