class Solution {
public:
    vector<string> medianSalary(vector<int>& ids, vector<string>& company, vector<int>& salary) { // @5
        int n = int(ids.size()); // @6
        vector<int> order; // @7
        for (int i = 0; i < n; ++i) { // @8
            order.push_back(i); // @9
        }
        sort(order.begin(),order.end(),[&](int i,int j){return tie(company[i],salary[i],ids[i]) < tie(company[j],salary[j],ids[j]);}); // @11
        vector<string> out; // @12
        int lo = 0; // @13
        while (lo < n) { // @14
            int hi = lo + 1; // @15
            while (hi < n && company[order[lo]] == company[order[hi]]) { // @16
                hi += 1; // @17
            }
            int left = lo + (hi - lo - 1) / 2; // @19
            int right = lo + (hi - lo) / 2; // @20
            for (int p = left; p < right + 1; ++p) { // @21
                int i = order[p]; // @22
                string row = to_string(ids[i]) + " " + company[i] + " " + to_string(salary[i]); // @23
                out.push_back(row); // @24
            }
            lo = hi; // @26
        }
        return out; // @28
    }
};
%%
auto ids=in.ints();auto company=in.words();auto salary=in.ints();
in.check(int(ids.size()) <= 32 && int(ids.size()) == int(company.size()) && int(ids.size()) == int(salary.size()),"列长度无效。");
in.check(set<int>(ids.begin(),ids.end()).size()==ids.size(),"员工编号重复。");
for(auto& c:company)in.check(regex_match(c,regex("[A-Za-z]{1,16}")),"公司名无效。");
return s.medianSalary(ids,company,salary);
