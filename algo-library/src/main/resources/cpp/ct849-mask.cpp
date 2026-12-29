class Solution {
public:
    vector<int> smallestSufficientTeam(const vector<string>& reqSkills, const vector<vector<string>>& people) { // @5
        int m = int(reqSkills.size()); // @6
        int n = int(people.size()); // @7
        int full = (1 << m) - 1; // @8
        vector<int> skills(n); // @9
        for (int i = 0; i < n; ++i) { // @10
            for (int j = 0; j < m; ++j) { // @11
                if (find(people[i].begin(), people[i].end(), reqSkills[j]) != people[i].end()) { // @12
                    skills[i] |= 1 << j; // @13
                }
            }
        }
        vector<int> team(full + 1); // @17
        fill(team.begin(), team.end(), -1); // @18
        team[0] = 0; // @19
        for (int i = 0; i < n; ++i) { // @20
            for (int mask = full; mask >= 0; --mask) { // @21
                if (team[mask] >= 0) { // @22
                    int next = mask | skills[i]; // @23
                    int choice = team[mask] | (1 << i); // @24
                    int size = popcount(unsigned(choice)); // @25
                    if (team[next] < 0 || popcount(unsigned(team[next])) > size) { // @26
                        team[next] = choice; // @27
                    }
                }
            }
        }
        int best = team[full]; // @32
        vector<int> answer(popcount(unsigned(best))); // @33
        int pos = 0; // @34
        for (int i = 0; i < n; ++i) { // @35
            if ((best & (1 << i)) != 0) { // @36
                answer[pos] = i; // @37
                ++pos; // @38
            }
        }
        return answer; // @41
    }
};
%%
auto req=in.words();
in.range(int(req.size()),1,10);
set<string> wanted, seen;
for(const auto& skill:req) in.check(skill.size()<=16 && skill.find_first_not_of("abcdefghijklmnopqrstuvwxyz")==string::npos && wanted.insert(skill).second,"所需技能应为不同的小写单词。");
int n=in.range(in.num(),1,12);
vector<vector<string>> people;
for(int i=0;i<n;++i){
    auto row=in.words();
    set<string> own;
    for(const auto& skill:row) in.check(wanted.count(skill) && own.insert(skill).second,"请核对技能名。");
    people.push_back(row);
    seen.insert(row.begin(),row.end());
}
in.check(seen==wanted,"技能无法覆盖。");
return s.smallestSufficientTeam(req,people);
