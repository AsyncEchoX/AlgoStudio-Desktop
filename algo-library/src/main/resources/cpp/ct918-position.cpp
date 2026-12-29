class Solution {
public:
    bool canFormArray(vector<int>& arr, vector<vector<int>>& pieces) { // @5
        int n = int(arr.size()); // @6
        vector<int> where(101); // @7
        for (int i = 0; i < n; ++i) { // @8
            where[arr[i]] = i + 1; // @9
        }
        for (auto& part : pieces) { // @11
            int start = where[part[0]]; // @12
            if (start == 0) { // @13
                return false; // @14
            }
            int size = int(part.size()); // @16
            for (int j = 1; j < size; ++j) { // @17
                if (where[part[j]] != start + j) { // @18
                    return false; // @19
                }
            }
        }
        return true; // @23
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=32,"数据尺寸无效。");
for(int x:a) in.range(x,1,100);
auto l=in.ints();
in.check(int(l.size())>=1 && int(l.size())<=32,"数据尺寸无效。");
for(int x:l) in.range(x,1,32);
auto b=in.ints();
in.check(int(b.size())>=1 && int(b.size())<=32,"数据尺寸无效。");
for(int x:b) in.range(x,1,100);
in.check(set<int>(a.begin(),a.end()).size()==a.size() && set<int>(b.begin(),b.end()).size()==b.size() && accumulate(l.begin(),l.end(),0)==int(a.size()) && a.size()==b.size(),"片段长度或元素唯一性无效。");
vector<vector<int>> pieces(l.size());int pos=0;
for(int i=0;i<int(l.size());i++){pieces[i].assign(b.begin()+pos,b.begin()+pos+l[i]);pos+=l[i];}


return s.canFormArray(a,pieces);
