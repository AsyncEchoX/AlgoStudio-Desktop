class Solution {
public:
    double findMaxAverage(const vector<int>& a,int k) { // @5
        int n = a.size(); // @6
        vector<long long> s(n+1); // @7
        for (int i=0;i<n;i++) { // @8
            s[i+1] = s[i]+a[i]; // @9
        }
        vector<int> hull(n+1); // @11
        int size = 0; // @12
        long long num = s[k], den = k; // @13
        for (int r=k;r<=n;r++) { // @14
            int x = r-k; // @15
            while (size>=2) { // @16
                int u = hull[size-2], v = hull[size-1]; // @17
                if ((s[v]-s[u])*(x-v)<(s[x]-s[v])*(v-u)) { // @18
                    break; // @19
                }
                size--; // @21
            }
            hull[size] = x; // @23
            size++; // @24
            int l = 0, h = size-1; // @25
            while (l<h) { // @26
                int m = (l+h)/2; // @27
                int u = hull[m], v = hull[m+1]; // @28
                if ((s[r]-s[u])*(r-v)<=(s[r]-s[v])*(r-u)) { // @29
                    l = m+1; // @30
                } else { // @31
                    h = m; // @32
                }
            }
            int start = hull[l]; // @35
            if ((s[r]-s[start])*den>num*(r-start)) { // @36
                num = s[r]-s[start]; // @37
                den = r-start; // @38
            }
        }
        return double(num)/den; // @41
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,-10000,10000);
return s.findMaxAverage(a,in.range(in.num(),1,int(a.size())));
