class Solution {
public:
    vector<int> sortArrayByParityII(vector<int>& a) { // @5
        int n = int(a.size()); // @6
        for (int i = 0; i < n; i++) { // @7
            int j = i; // @8
            while (a[j] % 2 != i % 2) { // @9
                j++; // @10
            }
            int x = a[j]; // @12
            while (j > i) { // @13
                a[j] = a[j - 1]; // @14
                j--; // @15
            }
            a[i] = x; // @17
        }
        return a; // @19
    }
};
%%
auto a=in.ints();
int odd=0;
for(int x:a) odd+=in.range(x,0,1000)%2;
in.check(a.size()<=32 && 2*odd==int(a.size()),"长度至多 32，奇偶各半。");
return s.sortArrayByParityII(a);
