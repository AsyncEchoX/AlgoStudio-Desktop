class Solution {
public:
    string secondHighestSalary(vector<int>& salary) { // @5
        int n = int(salary.size()); // @6
        sort(salary.begin(),salary.end()); // @7
        for (int i = n - 2; i >= 0; --i) { // @8
            if (salary[i] < salary[n - 1]) { // @9
                return to_string(salary[i]); // @10
            }
        }
        return "null"; // @13
    }
};
%%
auto a=in.ints();
in.check(a.size()<=32,"最多三十二条记录。");
return s.secondHighestSalary(a);
