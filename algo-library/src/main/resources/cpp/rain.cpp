class Solution {
public:
    long long trap(const vector<int>& h) { // @5
        int l = 0, r = int(h.size()) - 1; // @6
        int leftMax = 0, rightMax = 0; // @7
        long long water = 0; // @8
        while (l <= r) { // @9
            leftMax = max(leftMax, h[l]); // @10
            rightMax = max(rightMax, h[r]); // @11
            if (leftMax <= rightMax) { // @12
                water += leftMax - h[l++]; // @13
            } else { // @14
                water += rightMax - h[r--]; // @15
            }
        }
        return water; // @18
    }
};
%%
auto a = in.ints();
for (int x : a) in.check(x >= 0, "高度应非负");
return s.trap(a);
