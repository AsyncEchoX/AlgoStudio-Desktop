class Solution {
public:
    string nthSalary(vector<int>& salary, int k) { // @5
        int n = int(salary.size()); // @6
        set<int> top; // @7
        for (int x : salary) { // @8
            if (!top.count(x)) { // @9
                top.insert(x); // @10
                if (int(top.size()) > k) { // @11
                    top.erase(top.begin()); // @12
                }
            }
        }
        if (int(top.size()) == k) { // @16
            return to_string(*top.begin()); // @17
        }
        return string("null"); // @19
    }
};
%%
auto a=in.ints();int k=in.range(in.num(),1,2147483647);
in.check(int(a.size()) <= 40,"人数过多。");
return s.nthSalary(a,k);
