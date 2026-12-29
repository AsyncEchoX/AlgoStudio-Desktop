class Solution {
public:
    vector<string> managers(vector<int>& ids, vector<string>& names, vector<string>& dept, vector<int>& boss) { // @5
        int n = int(ids.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        stable_sort(order.begin(), order.end(), [&](int i, int j) { return ids[i] < ids[j]; }); // @11
        vector<string> out; // @12
        for (int i : order) { // @13
            int reports = 0; // @14
            for (int x : boss) { // @15
                if (x == ids[i]) { // @16
                    reports += 1; // @17
                }
            }
            if (reports >= 5) { // @20
                out.push_back(names[i]); // @21
            }
        }
        return out; // @24
    }
};
%%
auto ids=in.ints();auto names=in.words(),dept=in.words();auto boss=in.ints();
in.check(int(ids.size()) <= 32 && int(ids.size()) == int(names.size()) && int(ids.size()) == int(dept.size()) && int(ids.size()) == int(boss.size()),"各列数量必须相同且不超过三十二行。");
set<int> seen;for(int id:ids)in.check(id>0&&seen.insert(id).second,"编号无效。");

for(int i=0;i<int(ids.size());i++){in.check(boss[i]==0||(boss[i]!=ids[i]&&seen.count(boss[i])),"上级编号无效。");in.check(regex_match(names[i],regex("[A-Za-z]{1,20}"))&&regex_match(dept[i],regex("[A-Za-z]{1,20}")),"姓名或部门无效。");}


return s.managers(ids,names,dept,boss);
