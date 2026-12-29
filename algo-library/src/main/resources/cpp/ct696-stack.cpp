class Solution {
public:
    bool verifyPreorder(const vector<int>& a) { // @5
        vector<int> stack; // @6
        int low = 0; // @7
        for (int x : a) { // @8
            if (x <= low) { // @9
                return false; // @10
            }
            while (!stack.empty() && stack.back() < x) { // @12
                low = stack.back(); // @13
                stack.pop_back(); // 删除已转向的祖先。
            }
            stack.push_back(x); // @15
        }
        return true; // @17
    }
};
%%
auto a=in.ints();
in.check(a.size()<=40,"至多 40 项。");
set<int> seen;
for(int x:a) in.check(seen.insert(in.range(x,1,10000)).second,"数值须互异。");
return s.verifyPreorder(a);
