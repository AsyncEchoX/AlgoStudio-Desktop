class Solution {
public:
    bool validateBinaryTreeNodes(int n,const vector<int>& left,const vector<int>& right) { // @5
        vector<int> degree(n); // @6
        for (int u=0;u<n;u++) { // @7
            array<int,2> children={left[u],right[u]}; // @8
            for (int v:children) { // @9
                if (v!=-1) { // @10
                    degree[v]++; // @11
                    if (degree[v]>1) { // @12
                        return false; // @13
                    }
                }
            }
        }
        int root=-1; // @18
        for (int i=0;i<n;i++) { // @19
            if (degree[i]==0) { // @20
                if (root!=-1) { // @21
                    return false; // @22
                }
                root=i; // @24
            }
        }
        if (root==-1) { // @27
            return false; // @28
        }
        deque<int> q; // @30
        q.push_back(root); // @31
        int count=0; // @32
        while (!q.empty()) { // @33
            int u=q.front(); // @34
            q.pop_front(); // 移除已访问的队首。
            count++; // @35
            if (left[u]!=-1) { // @36
                q.push_back(left[u]); // @37
            }
            if (right[u]!=-1) { // @39
                q.push_back(right[u]); // @40
            }
        }
        return count==n; // @43
    }
};
%%
auto left=in.ints(); auto right=in.ints(); int n=left.size(); in.check(n>=1 && n<=40 && right.size()==n,"两行应等长且各有 1 至 40 项。"); for(int x:left) in.range(x,-1,n-1); for(int x:right) in.range(x,-1,n-1); return s.validateBinaryTreeNodes(n,left,right);
