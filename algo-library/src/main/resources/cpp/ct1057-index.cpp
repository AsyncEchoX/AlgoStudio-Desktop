class Solution {
public:
    vector<string> aboveManager(const vector<int>& ids,const vector<string>& names,const vector<int>& salary,const vector<int>& manager) { // @5
        vector<string> out; // @6
        map<int,int> row; // @7
        for (int i=0;i<int(ids.size());i++) { // @8
            row[ids[i]]=i; // @9
        }
        for (const auto& entry:row) { // @11
            int key=entry.first; // 有序映射的键就是当前员工编号。
            int i=row.at(key); // @12
            if (manager[i]!=0) { // @13
                int boss=row.at(manager[i]); // @14
                if (salary[i]>salary[boss]) { // @15
                    out.push_back(names[i]); // @16
                }
            }
        }
        return out; // @20
    }
};
%%
auto ids=in.ints();
auto names=in.words();
auto salary=in.ints();
auto manager=in.ints();
size_t n=ids.size();
in.check(n<=40 && names.size()==n && salary.size()==n && manager.size()==n,"四行应等长，人数不超过 40。");
set<int> keys;
for(size_t i=0;i<n;i++){
    in.check(ids[i]>0 && keys.insert(ids[i]).second,"员工编号应为不重复的正整数。");
    in.check(!names[i].empty() && names[i].size()<=32 && all_of(names[i].begin(),names[i].end(),[](char c){return (c>='A' && c<='Z') || (c>='a' && c<='z');}),"姓名应为 1 至 32 个英文字母。");
}
for(size_t i=0;i<n;i++) in.check(manager[i]==0 || (keys.count(manager[i]) && manager[i]!=ids[i]),"经理应为其他员工，无经理写 0。");
return s.aboveManager(ids,names,salary,manager);
