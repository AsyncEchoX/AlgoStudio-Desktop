class Solution {
public:
    double findMaxAverage(const vector<int>& a,int k) { // @5
        int n = a.size(); // @6
        double best = -numeric_limits<double>::max(); // @7
        for (int l=0;l+k<=n;l++) { // @8
            long long sum = 0; // @9
            for (int r=l;r<n;r++) { // @10
                sum += a[r]; // @11
                int len = r-l+1; // @12
                if (len>=k) { // @13
                    double mean = double(sum)/len; // @14
                    best = max(best,mean); // @15
                }
            }
        }
        return best; // @19
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,-10000,10000);
return s.findMaxAverage(a,in.range(in.num(),1,int(a.size())));
