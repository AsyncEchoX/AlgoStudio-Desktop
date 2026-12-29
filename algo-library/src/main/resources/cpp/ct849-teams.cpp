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
        int limit = 1 << n; // @17
        vector<int> cover(limit); // @18
        int best = limit - 1; // @19
        int size = n; // @20
        for (int mask = 1; mask < limit; ++mask) { // @21
            int prev = mask & (mask - 1); // @22
            int i = countr_zero(unsigned(mask)); // @23
            cover[mask] = cover[prev] | skills[i]; // @24
            if (cover[mask] == full) { // @25
                int count = popcount(unsigned(mask)); // @26
                if (count < size) { // @27
                    best = mask; // @28
                    size = count; // @29
                }
            }
        }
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
