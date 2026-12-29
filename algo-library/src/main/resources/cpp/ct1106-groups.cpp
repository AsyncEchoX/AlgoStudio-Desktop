class Solution {
public:
    int poorPigs(int buckets, int die, int total) { // @5
        int rounds = total / die; // @6
        int pigs = 0; // @7
        int capacity = 1; // @8
        vector<int> ways(11); // @9
        ways[0] = 1; // @10
        while (capacity < buckets) { // @11
            pigs += 1; // @12
            capacity = 1; // @13
            for (int step = 0; step < pigs; ++step) { // @14
                int k = pigs - step; // @15
                ways[k] += ways[k - 1] * rounds; // @16
                capacity += ways[k]; // @17
            }
        }
        return pigs; // @20
    }
};
%%
int b=in.range(in.num(),1,1000);
int d=in.range(in.num(),1,100);
int t=in.range(in.num(),d,100);
return s.poorPigs(b,d,t);
