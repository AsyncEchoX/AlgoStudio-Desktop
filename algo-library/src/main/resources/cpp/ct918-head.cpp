class Solution {
public:
    bool canFormArray(vector<int>& arr, vector<vector<int>>& pieces) { // @5
        int n = int(arr.size()); // @6
        vector<int> head(101); // @7
        int m = int(pieces.size()); // @8
        for (int i = 0; i < m; ++i) { // @9
            int first = pieces[i][0]; // @10
            head[first] = i + 1; // @11
        }
        int pos = 0; // @13
        while (pos < n) { // @14
            int id = head[arr[pos]] - 1; // @15
            if (id < 0) { // @16
                return false; // @17
            }
            for (int x : pieces[id]) { // @19
                if (pos >= n || arr[pos] != x) { // @20
                    return false; // @21
                }
                pos += 1; // @23
            }
        }
        return true; // @26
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
