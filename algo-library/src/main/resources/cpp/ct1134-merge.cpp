class Solution {
public:
    int compute(const vector<int>& a,const vector<int>& b) { // @5
        SparseVector left(a); // @6
        SparseVector right(b); // @7
        return left.dotProduct(right); // @8
    }
    struct SparseVector { // @10
        vector<int> pos; // @11
        vector<int> val; // @12
        SparseVector(const vector<int>& a) { // @13
            for (int i=0;i<int(a.size());i++) { // @14
                if (a[i]!=0) { // @15
                    pos.push_back(i); // @16
                    val.push_back(a[i]); // @17
                }
            }
        }
        int dotProduct(const SparseVector& other) { // @21
            int total=0; // @22
            int i=0; // @23
            int j=0; // @24
            while (i<int(pos.size()) && j<int(other.pos.size())) { // @25
                int x=pos[i]; // @26
                int y=other.pos[j]; // @27
                if (x==y) { // @28
                    total+=val[i]*other.val[j]; // @29
                }
                if (x<=y) { // @31
                    i++; // @32
                }
                if (y<=x) { // @34
                    j++; // @35
                }
            }
            return total; // @38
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
