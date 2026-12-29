class Solution {
public:
    vector<string> teamScores(vector<int>& ids, vector<string>& names, vector<vector<int>>& matches) { // @5
        int n = int(ids.size()); // @6
        vector<int> score(n); // @7
        unordered_map<int,int> pos; // @8
        for (int i = 0; i < n; ++i) { // @9
            pos[ids[i]] = i; // @10
        }
        for (auto& p : matches) { // @12
            int home = pos.at(p[0]); // @13
            int away = pos.at(p[1]); // @14
            if (p[2] == p[3]) { // @15
                score[home] += 1; // @16
                score[away] += 1; // @17
            }
            else { // @19
                int winner = p[2] > p[3] ? home : away; // @20
                score[winner] += 3; // @21
            }
        }
        vector<int> order(n); // @24
        for (int i = 0; i < n; ++i) { // @25
            order[i] = i; // @26
        }
        sort(order.begin(), order.end(), [&](int i, int j) { return score[i] != score[j] ? score[i] > score[j] : ids[i] < ids[j]; }); // @28
        vector<string> out; // @29
        for (int i : order) { // @30
            string row = to_string(ids[i]) + " " + names[i] + " " + to_string(score[i]); // @31
            out.push_back(row); // @32
        }
        return out; // @34
    }
};
%%
auto ids=in.ints();auto names=in.words();auto a=in.grid();
in.check(int(ids.size()) >= 1 && int(ids.size()) <= 16 && int(ids.size()) == int(names.size()) && int(a.size()) <= 32 && (int(a.size()) == 0 || int(a[0].size()) == 4),"球队或比赛数量无效。");
set<int> teams(ids.begin(),ids.end());in.check(teams.size()==ids.size(),"队号重复。");
for(auto& t:names)in.check(regex_match(t,regex("[a-zA-Z]{1,16}")),"队名无效。");
for(auto& p:a)in.check(teams.count(p[0])&&teams.count(p[1])&&p[0]!=p[1]&&p[2]>=0&&p[3]>=0,"比赛信息无效。");
return s.teamScores(ids,names,a);
