class Solution {
public:
    bool validateBinaryTreeNodes(int n,const vector<int>& left,const vector<int>& right) { // @5
        vector<int> degree(n); // @6
        vector<int> parent(n); // @7
        vector<int> size(n); // @8
        int parts=n; // @9
        for (int i=0;i<n;i++) { // @10
            parent[i]=i; // @11
            size[i]=1; // @12
        }
        for (int u=0;u<n;u++) { // @14
            array<int,2> children={left[u],right[u]}; // @15
            for (int v:children) { // @16
                if (v!=-1) { // @17
                    degree[v]++; // @18
                    if (degree[v]>1) { // @19
                        return false; // @20
                    }
                    int a=u; // @22
                    int b=v; // @23
                    while (parent[a]!=a) { // @24
                        a=parent[a]; // @25
                    }
                    while (parent[b]!=b) { // @27
                        b=parent[b]; // @28
                    }
                    if (a==b) { // @30
                        return false; // @31
                    }
                    if (size[a]<size[b]) { // @33
                        int tmp=a; // @34
                        a=b; // @35
                        b=tmp; // @36
                    }
                    parent[b]=a; // @38
                    size[a]+=size[b]; // @39
                    parts--; // @40
                }
            }
        }
        return parts==1; // @44
    }
};
%%
auto left=in.ints(); auto right=in.ints(); int n=left.size(); in.check(n>=1 && n<=40 && right.size()==n,"两行应等长且各有 1 至 40 项。"); for(int x:left) in.range(x,-1,n-1); for(int x:right) in.range(x,-1,n-1); return s.validateBinaryTreeNodes(n,left,right);
