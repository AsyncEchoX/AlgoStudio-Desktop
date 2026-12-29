class Solution {
public:
    string nthSalary(vector<int>& salary, int k) { // @5
        int n = int(salary.size()); // @6
        sort(salary.begin(), salary.end()); // @7
        int rank = 0; // @8
        for (int step = 0; step < n; ++step) { // @9
            int i = n - 1 - step; // @10
            if (step == 0 || salary[i] != salary[i + 1]) { // @11
                rank += 1; // @12
                if (rank == k) { // @13
                    return to_string(salary[i]); // @14
                }
            }
        }
        return string("null"); // @18
    }
};
%%
auto a=in.ints();int k=in.range(in.num(),1,2147483647);
in.check(int(a.size()) <= 40,"人数过多。");
return s.nthSalary(a,k);
