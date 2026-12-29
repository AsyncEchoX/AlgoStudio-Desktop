class Solution {
public:
    vector<string> topThreeSalaries(vector<int>& departments, vector<string>& labels, vector<string>& people, vector<int>& pay, vector<int>& team) { // @5
        int n = int(people.size()); // @6
        int d = int(departments.size()); // @7
        vector<string> names(101); // @8
        for (int i = 0; i < d; ++i) { // @9
            names[departments[i]] = labels[i]; // @10
        }
        vector<string> out; // @12
        for (int u = 1; u < 101; ++u) { // @13
            if (!names[u].empty()) { // @14
                for (int i = 0; i < n; ++i) { // @15
                    if (team[i] == u) { // @16
                        unordered_set<int> higher; // @17
                        for (int j = 0; j < n; ++j) { // @18
                            if (team[j] == u && pay[j] > pay[i]) { // @19
                                higher.insert(pay[j]); // @20
                            }
                        }
                        if (higher.size() < 3) { // @23
                            string row = names[u] + " " + people[i] + " " + to_string(pay[i]); // @24
                            out.push_back(row); // @25
                        }
                    }
                }
            }
        }
        return out; // @31
    }
};
%%
auto d=in.ints(); auto names=in.words(), people=in.words(); auto pay=in.ints(), team=in.ints();
in.check(!d.empty() && d.size()<=8 && d.size()==names.size() && set<int>(d.begin(),d.end()).size()==d.size(),"部门信息无效。");
in.check(people.size()<=20 && people.size()==pay.size() && team.size()==pay.size(),"员工信息长度不一致。");
for(int x:d) in.range(x,1,100);
for(auto& a:{names,people}) for(auto& x:a) in.check(regex_match(x,regex("[a-zA-Z]{1,16}")),"名称无效。");
for(int x:pay) in.check(x>=0,"工资不能为负。");
for(int x:team) in.check(find(d.begin(),d.end(),x)!=d.end(),"员工所属部门不存在。");
return s.topThreeSalaries(d,names,people,pay,team);
