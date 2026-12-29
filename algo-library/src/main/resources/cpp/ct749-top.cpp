class Solution {
public:
    string secondHighestSalary(vector<int>& salary) { // @5
        int n = int(salary.size()); // @6
        long long first = -2147483649LL; // @7
        long long second = -2147483649LL; // @8
        for (int i = 0; i < n; ++i) { // @9
            int x = salary[i]; // @10
            if (x > first) { // @11
                second = first; // @12
                first = x; // @13
            }
            else { // @15
                if (x < first && x > second) { // @16
                    second = x; // @17
                }
            }
        }
        if (second >= -2147483648LL) { // @21
            return to_string(second); // @22
        }
        return "null"; // @24
    }
};
%%
auto a=in.ints();
in.check(a.size()<=32,"最多三十二条记录。");
return s.secondHighestSalary(a);
