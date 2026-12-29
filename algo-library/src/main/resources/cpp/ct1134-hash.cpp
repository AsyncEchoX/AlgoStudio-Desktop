class Solution {
public:
    int compute(const vector<int>& a,const vector<int>& b) { // @5
        SparseVector left(a); // @6
        SparseVector right(b); // @7
        return left.dotProduct(right); // @8
    }
    struct SparseVector { // @10
        vector<int> index; // @11
        unordered_map<int,int> values; // @12
        SparseVector(const vector<int>& a) { // @13
            for (int i=0;i<int(a.size());i++) { // @14
                if (a[i]!=0) { // @15
                    index.push_back(i); // @16
                    values[i]=a[i]; // @17
                }
            }
        }
        int dotProduct(const SparseVector& other) { // @21
            int total=0; // @22
            bool first=index.size()<=other.index.size(); // @23
            const SparseVector& small=first?*this:other; // @24
            const SparseVector& large=first?other:*this; // @25
            for (int i:small.index) { // @26
                int x=small.values.at(i); // @27
                int y=large.values.count(i)?large.values.at(i):0; // @28
                total+=x*y; // @29
            }
            return total; // @31
        }
    };
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=60,"数量应为 1 至 60 项。");
for(int x:a) in.range(x,-100,100);
auto b=in.ints();
in.check(int(b.size())>=1 && int(b.size())<=60,"数量应为 1 至 60 项。");
for(int x:b) in.range(x,-100,100);
in.check(a.size()==b.size(),"两行需要等长。"); return s.compute(a,b);
