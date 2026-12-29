class Solution {
public:
    vector<string> medianSalary(vector<int>& ids, vector<string>& company, vector<int>& salary) { // @5
        int n = int(ids.size()); // @6
        vector<int> order; // @7
        for (int i = 0; i < n; ++i) { // @8
            int balance = 0; // @9
            for (int j = 0; j < n; ++j) { // @10
                if (i != j && company[i] == company[j]) { // @11
                    bool earlier = salary[j] < salary[i] || (salary[j] == salary[i] && ids[j] < ids[i]); // @12
                    balance += earlier ? 1 : -1; // @13
                }
            }
            if (abs(balance) <= 1) { // @16
                order.push_back(i); // @17
            }
        }
        sort(order.begin(),order.end(),[&](int i,int j){return tie(company[i],salary[i],ids[i]) < tie(company[j],salary[j],ids[j]);}); // @20
        vector<string> out; // @21
        for (int i : order) { // @22
            string row = to_string(ids[i]) + " " + company[i] + " " + to_string(salary[i]); // @23
            out.push_back(row); // @24
        }
        return out; // @26
    }
};
%%
auto ids=in.ints();auto company=in.words();auto salary=in.ints();
in.check(int(ids.size()) <= 32 && int(ids.size()) == int(company.size()) && int(ids.size()) == int(salary.size()),"列长度无效。");
in.check(set<int>(ids.begin(),ids.end()).size()==ids.size(),"员工编号重复。");
for(auto& c:company)in.check(regex_match(c,regex("[A-Za-z]{1,16}")),"公司名无效。");
return s.medianSalary(ids,company,salary);
