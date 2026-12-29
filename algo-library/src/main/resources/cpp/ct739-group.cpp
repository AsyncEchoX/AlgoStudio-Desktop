class Solution {
public:
    vector<string> departmentHighestSalary(vector<int>& departments, vector<string>& labels, vector<string>& people, vector<int>& pay, vector<int>& team) { // @5
        int n = int(people.size()); // @6
        int d = int(departments.size()); // @7
        vector<string> names(101); // @8
        for (int i = 0; i < d; ++i) { // @9
            names[departments[i]] = labels[i]; // @10
        }
        vector<string> out; // @12
        vector<int> best(101); // @13
        vector<vector<int>> ids; // @14
        for (int i = 0; i < 101; ++i) { // @15
            ids.emplace_back(); // @16
        }
        for (int i = 0; i < n; ++i) { // @18
            int u = team[i]; // @19
            if (pay[i] > best[u]) { // @20
                best[u] = pay[i]; // @21
                ids[u].clear(); // @22
            }
            if (pay[i] == best[u]) { // @24
                ids[u].push_back(i); // @25
            }
        }
        for (int u = 1; u < 101; ++u) { // @28
            for (int i : ids[u]) { // @29
                string row = names[u] + " " + people[i] + " " + to_string(pay[i]); // @30
                out.push_back(row); // @31
            }
        }
        return out; // @34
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
return s.departmentHighestSalary(d,names,people,pay,team);
